"""
AgroSense AI - Colab Trained Models Inference Suite
Loads and executes the user's Google Colab trained models:
1. Apple Leaf Disease Specialist (EfficientNet-B0: healthy, rust, scab - 98.46% test acc)
2. Grape Leaf Disease Specialist (EfficientNet-B0: BlackRot, Esca, Healthy, LeafBlight - 99.05% test acc)
3. Citrus Leaf Disease Segmentation Specialist (Improved SegFormer MiT-B0: CC, CGS, CLM - 98.87% pixel acc)
4. PlantVillage 38-Class General Classifier (EfficientNet-B0 Keras on PyTorch backend - 96.81% test acc)
"""

import io
import json
import logging
import os
import time
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from PIL import Image, ImageOps

os.environ.setdefault("KERAS_BACKEND", "torch")

import torch
import torch.nn as nn
import torch.nn.functional as F
from torchvision import transforms
from torchvision.models import efficientnet_b0

from .hf_classifier import HF_CLASS_METADATA

try:
    from app.kb_data import DISEASES_KB_MAP
except ImportError:
    from ..kb_data import DISEASES_KB_MAP

logger = logging.getLogger(__name__)

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(CURRENT_DIR)
COLAB_MODELS_DIR = os.path.join(BACKEND_DIR, "models", "colab_trained")

APPLE_MODEL_PATH = os.path.join(COLAB_MODELS_DIR, "Apple_EfficientNetB0_deployment.pth")
GRAPE_MODEL_PATH = os.path.join(COLAB_MODELS_DIR, "Grape_EfficientNetB0_deployment.pth")
CITRUS_MODEL_DIR = os.path.join(COLAB_MODELS_DIR, "citrus_segformer")
PV_KERAS_PATH = os.path.join(COLAB_MODELS_DIR, "AgroSense_AI_Final_EfficientNetB0.keras")
PV_CLASSES_PATH = os.path.join(COLAB_MODELS_DIR, "AgroSense_AI_Class_Names.json")
PV_CONFIG_PATH = os.path.join(BACKEND_DIR, "models", "plant_disease_config.json")

APPLE_LABEL_MAP = {
    "healthy": "Healthy Apple",
    "rust": "Cedar Apple Rust",
    "scab": "Apple Scab",
}

GRAPE_LABEL_MAP = {
    "Grape__BlackRot": "Grape with Black Rot",
    "Grape__Esca": "Grape with Esca (Black Measles)",
    "Grape__Healthy": "Healthy Grape Plant",
    "Grape__LeafBlight": "Grape with Isariopsis Leaf Spot",
}

CITRUS_META_MAP: Dict[str, Dict[str, Any]] = {
    "CC": {
        "kb_id": "citrus_canker",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "diseaseName": "Citrus - Bacterial Canker (CC)",
        "diseaseNameHi": "नींबू - जीवाणु कैंकर (CC - Citrus Canker)",
        "pathogen": "Xanthomonas citri subsp. citri",
        "pathogenType": "Bacterial Pathogen",
        "pathogenTypeHi": "जीवाणु जनित रोगकारक",
        "severity": "severe",
        "optimalConditions": "26°C - 35°C accompanied by windstorms and wet weather",
        "optimalConditionsHi": "26°C - 35°C तापमान और आंधी-बारिश का मौसम",
        "spreadRisk": "Critical (Wind-driven rain and leafminer vectors)",
        "spreadRiskHi": "गंभीर (तेज आंधी-बारिश और लीफमाइनर कीटों से फैलाव)",
    },
    "CGS": {
        "kb_id": "citrus_greasy_spot",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "diseaseName": "Citrus - Greasy Spot (CGS)",
        "diseaseNameHi": "नींबू - ग्रीसी स्पॉट / तैलीय धब्बा (CGS)",
        "pathogen": "Zasmidium citri-griseum (Mycosphaerella citri)",
        "pathogenType": "Fungal Pathogen (Mycosphaerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "severity": "moderate",
        "optimalConditions": "25°C - 32°C with >90% relative humidity and heavy dew",
        "optimalConditionsHi": "25°C - 32°C तापमान और 90% से अधिक नमी",
        "spreadRisk": "High during warm humid nights from orchard leaf litter",
        "spreadRiskHi": "गर्म और उमस भरी रातों में गिरी पत्तियों से उच्च फैलाव",
    },
    "CLM": {
        "kb_id": "citrus_leaf_miner",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "diseaseName": "Citrus - Leaf Miner (CLM)",
        "diseaseNameHi": "नींबू - लीफ माइनर / पर्ण सुरंगक कीट (CLM)",
        "pathogen": "Phyllocnistis citrella Stainton",
        "pathogenType": "Insect Pest Larval Infestation",
        "pathogenTypeHi": "लीफ माइनर कीट प्रकोप",
        "severity": "moderate",
        "optimalConditions": "24°C - 34°C coinciding with tender new leaf flush",
        "optimalConditionsHi": "24°C - 34°C तापमान और नई पत्तियों का फुटाव",
        "spreadRisk": "High on new flushes; larval tunnels predispose leaves to canker",
        "spreadRiskHi": "नई कोपलों पर तीव्र प्रकोप (कैंकर रोग को बढ़ावा देता है)",
    },
    "Healthy": {
        "kb_id": "citrus_healthy",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "diseaseName": "Citrus - Healthy Specimen",
        "diseaseNameHi": "नींबू व संतरा - पूर्ण स्वस्थ पेड़ व पत्तियां",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "severity": "mild",
        "optimalConditions": "22°C - 32°C with full sunlight and well-drained soil",
        "optimalConditionsHi": "22°C - 32°C तापमान, भरपूर धूप और अच्छी जल निकासी",
        "spreadRisk": "No pathogen activity detected",
        "spreadRiskHi": "कोई रोग सक्रियता नहीं",
    },
}

DEFAULT_REMEDIES = {
    "organic": [
        "Spray Bacillus subtilis bio-fungicide @ 5ml/L or cold-pressed Neem Oil (1500ppm) @ 3-5ml/L at dusk.",
        "Apply Trichoderma viride / harzianum bio-agent (10g/L) to suppress foliar lesions.",
    ],
    "organicHi": [
        "जैव कवकनाशी: बैसिलस सबटिलिस (5 मिली/लीटर) अथवा शुद्ध नीम तेल (3-5 मिली/लीटर) का शाम को छिड़काव करें।",
        "ट्राइकोडर्मा विरिडी जैव-घोल (10 ग्राम/लीटर) से पत्तियों पर स्प्रे करें।",
    ],
    "chemical": [
        "Targeted Fungicide: Mancozeb 75% WP @ 2.5g/L or Copper Oxychloride 50% WP @ 2.5g/L.",
        "Systemic Curative: Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L.",
    ],
    "chemicalHi": [
        "सटीक कवकनाशी: मैंकोजेब 75% WP (2.5 ग्राम/लीटर) अथवा कॉपर ऑक्सीक्लोराइड का छिड़काव करें।",
        "प्रणालीगत उपचार: एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) का छिड़काव करें।",
    ],
    "prevention": [
        "Prune affected lower leaves and disinfect tools using 70% isopropyl alcohol.",
        "Adopt drip fertigation; avoid overhead sprinkler irrigation.",
    ],
    "preventionHi": [
        "संक्रमित पत्तियों को काटकर खेत से दूर नष्ट करें और औजारों को साफ रखें।",
        "केवल ड्रिप (टपक) सिंचाई अपनाएं; फव्वारा सिंचाई से बचें।",
    ],
    "irrigation": [
        "Irrigate strictly during early morning hours to allow rapid canopy drying."
    ],
    "irrigationHi": [
        "सुबह के समय ही सिंचाई करें ताकि दोपहर से पहले पत्तियां सूख जाएं।"
    ],
}


def _resolve_remedies(kb_id: str) -> Dict[str, List[str]]:
    remedies = {k: list(v) for k, v in DEFAULT_REMEDIES.items()}
    kb_entry = DISEASES_KB_MAP.get(kb_id)
    if kb_entry and "remedies" in kb_entry:
        kb_rems = kb_entry["remedies"]
        for k in remedies:
            if kb_rems.get(k):
                remedies[k] = kb_rems[k]
    return remedies


class ColabModelSuite:
    """Singleton orchestrator for all Colab-trained specialist and general models."""

    _instance: Optional["ColabModelSuite"] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return

        self.device = torch.device("cpu")
        self.preprocess_224 = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])

        self.apple_model: Optional[nn.Module] = None
        self.apple_classes: List[str] = []

        self.grape_model: Optional[nn.Module] = None
        self.grape_classes: List[str] = []

        self.citrus_model = None
        self.citrus_classes = {0: "Background", 1: "CC", 2: "CGS", 3: "CLM"}

        self.pv_model = None
        self.pv_labels: Dict[str, str] = {}

        self._load_models()
        self._initialized = True

    def _load_efficientnet_pth(self, path: str) -> Tuple[Optional[nn.Module], List[str]]:
        if not os.path.exists(path):
            return None, []
        try:
            pkg = torch.load(path, map_location=self.device, weights_only=False)
            classes = list(pkg["class_names"])
            model = efficientnet_b0(weights=None)
            model.classifier[1] = nn.Linear(model.classifier[1].in_features, len(classes))
            model.load_state_dict(pkg["state_dict"])
            model.to(self.device).eval()
            return model, classes
        except Exception as err:
            logger.error(f"[ColabModels] Failed loading EfficientNet-B0 from {path}: {err}")
            return None, []

    def _load_models(self):
        self.apple_model, self.apple_classes = self._load_efficientnet_pth(APPLE_MODEL_PATH)
        if self.apple_model:
            logger.info(f"[ColabModels] Loaded Apple EfficientNet-B0: {self.apple_classes}")

        self.grape_model, self.grape_classes = self._load_efficientnet_pth(GRAPE_MODEL_PATH)
        if self.grape_model:
            logger.info(f"[ColabModels] Loaded Grape EfficientNet-B0: {self.grape_classes}")

        if os.path.exists(CITRUS_MODEL_DIR):
            try:
                from transformers import SegformerForSemanticSegmentation
                self.citrus_model = SegformerForSemanticSegmentation.from_pretrained(CITRUS_MODEL_DIR).to(self.device)
                self.citrus_model.eval()
                logger.info("[ColabModels] Loaded Citrus Improved SegFormer MiT-B0.")
            except Exception as err:
                logger.error(f"[ColabModels] Failed loading Citrus SegFormer: {err}")

        if os.path.exists(PV_KERAS_PATH) and os.path.exists(PV_CONFIG_PATH):
            try:
                import keras
                self.pv_model = keras.models.load_model(PV_KERAS_PATH, compile=False)
                with open(PV_CONFIG_PATH, "r", encoding="utf-8") as f:
                    self.pv_labels = json.load(f).get("id2label", {})
                logger.info("[ColabModels] Loaded 38-Class PlantVillage EfficientNet-B0 (Keras/Torch).")
            except Exception as err:
                logger.error(f"[ColabModels] Failed loading PlantVillage Keras model: {err}")

    def is_available(self) -> bool:
        return any([self.apple_model, self.grape_model, self.citrus_model, self.pv_model])

    def _build_classification_response(
        self,
        top_label: str,
        raw_prob: float,
        top_predictions: List[Dict[str, Any]],
        is_uncertain: bool,
        inference_ms: int,
        model_version: str,
        bounding_boxes: Optional[List[Dict[str, Any]]] = None,
        custom_meta: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        meta = custom_meta or HF_CLASS_METADATA.get(top_label) or {
            "kb_id": top_label.lower().replace(" ", "_"),
            "crop": top_label.split(" ")[0],
            "cropHi": top_label.split(" ")[0],
            "category": "vegetables",
            "diseaseName": top_label,
            "diseaseNameHi": top_label,
            "pathogen": "Botanical Pathogen",
            "pathogenType": "Fungal Pathogen" if "healthy" not in top_label.lower() else "Healthy",
            "pathogenTypeHi": "रोगकारक",
            "severity": "moderate" if "healthy" not in top_label.lower() else "mild",
            "optimalConditions": "20°C - 28°C with moderate relative humidity",
            "optimalConditionsHi": "20°C - 28°C तापमान और मध्यम आर्द्रता",
            "spreadRisk": "Moderate foliar spread",
            "spreadRiskHi": "मध्यम फैलाव",
        }
        return {
            "crop": meta["crop"],
            "cropHi": meta["cropHi"],
            "name": f"{meta['crop']} Pathology Diagnostic",
            "nameHi": f"{meta['cropHi']} पादप रोग निदान",
            "category": meta["category"],
            "diseaseName": meta["diseaseName"],
            "diseaseNameHi": meta["diseaseNameHi"],
            "pathogen": meta["pathogen"],
            "pathogenType": meta["pathogenType"],
            "pathogenTypeHi": meta.get("pathogenTypeHi", "रोगकारक"),
            "confidence": round(raw_prob * 100.0, 1),
            "severity": meta["severity"],
            "spreadRisk": meta["spreadRisk"],
            "spreadRiskHi": meta["spreadRiskHi"],
            "optimalConditions": meta["optimalConditions"],
            "optimalConditionsHi": meta["optimalConditionsHi"],
            "boundingBoxes": bounding_boxes or [],
            "remedies": _resolve_remedies(meta.get("kb_id", "")),
            "modelSource": model_version,
            "modelVersion": model_version,
            "uncertain": is_uncertain,
            "topPredictions": top_predictions,
            "processingTimeMs": inference_ms,
        }

    def _predict_apple(self, img: Image.Image) -> Dict[str, Any]:
        t0 = time.time()
        tensor = self.preprocess_224(img).unsqueeze(0).to(self.device)
        with torch.inference_mode():
            probs = torch.softmax(self.apple_model(tensor), dim=1)[0].cpu().numpy()
        ms = int((time.time() - t0) * 1000)

        sorted_idx = np.argsort(probs)[::-1]
        top_idx = int(sorted_idx[0])
        top_raw = self.apple_classes[top_idx]
        top_label = APPLE_LABEL_MAP.get(top_raw, top_raw)
        raw_prob = float(probs[top_idx])
        second_prob = float(probs[sorted_idx[1]]) if len(sorted_idx) > 1 else 0.0
        is_uncertain = bool(raw_prob * 100.0 < 50.0 or (raw_prob - second_prob) * 100.0 < 15.0)

        top_predictions = []
        for idx in sorted_idx:
            raw_name = self.apple_classes[int(idx)]
            canonical = APPLE_LABEL_MAP.get(raw_name, raw_name)
            c_meta = HF_CLASS_METADATA.get(canonical, {})
            conf = round(float(probs[int(idx)]) * 100.0, 2)
            top_predictions.append({
                "class_id": int(idx),
                "classId": int(idx),
                "label": canonical,
                "crop": "Apple",
                "diseaseName": c_meta.get("diseaseName", canonical),
                "confidence": conf,
                "probability": conf,
                "prob": conf,
            })

        return self._build_classification_response(
            top_label=top_label,
            raw_prob=raw_prob,
            top_predictions=top_predictions,
            is_uncertain=is_uncertain,
            inference_ms=ms,
            model_version="colab-apple-efficientnet-b0",
        )

    def _predict_grape(self, img: Image.Image) -> Dict[str, Any]:
        t0 = time.time()
        tensor = self.preprocess_224(img).unsqueeze(0).to(self.device)
        with torch.inference_mode():
            probs = torch.softmax(self.grape_model(tensor), dim=1)[0].cpu().numpy()
        ms = int((time.time() - t0) * 1000)

        sorted_idx = np.argsort(probs)[::-1]
        top_idx = int(sorted_idx[0])
        top_raw = self.grape_classes[top_idx]
        top_label = GRAPE_LABEL_MAP.get(top_raw, top_raw)
        raw_prob = float(probs[top_idx])
        second_prob = float(probs[sorted_idx[1]]) if len(sorted_idx) > 1 else 0.0
        is_uncertain = bool(raw_prob * 100.0 < 50.0 or (raw_prob - second_prob) * 100.0 < 15.0)

        top_predictions = []
        for idx in sorted_idx:
            raw_name = self.grape_classes[int(idx)]
            canonical = GRAPE_LABEL_MAP.get(raw_name, raw_name)
            c_meta = HF_CLASS_METADATA.get(canonical, {})
            conf = round(float(probs[int(idx)]) * 100.0, 2)
            top_predictions.append({
                "class_id": int(idx),
                "classId": int(idx),
                "label": canonical,
                "crop": "Grape",
                "diseaseName": c_meta.get("diseaseName", canonical),
                "confidence": conf,
                "probability": conf,
                "prob": conf,
            })

        return self._build_classification_response(
            top_label=top_label,
            raw_prob=raw_prob,
            top_predictions=top_predictions,
            is_uncertain=is_uncertain,
            inference_ms=ms,
            model_version="colab-grape-efficientnet-b0",
        )

    def _predict_citrus_segformer(self, img: Image.Image) -> Dict[str, Any]:
        t0 = time.time()
        size = 512
        resized = img.resize((size, size), Image.Resampling.BILINEAR)
        arr = np.asarray(resized, dtype=np.float32) / 255.0
        mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
        std = np.array([0.229, 0.224, 0.225], dtype=np.float32)
        arr = (arr - mean) / std
        tensor = torch.from_numpy(np.ascontiguousarray(arr.transpose(2, 0, 1))).unsqueeze(0).to(self.device)

        with torch.inference_mode():
            logits = self.citrus_model(pixel_values=tensor).logits
            logits = F.interpolate(logits.float(), size=(size, size), mode="bilinear", align_corners=False)
            probs = torch.softmax(logits, dim=1)[0].cpu().numpy()  # (4, 512, 512)
            mask = logits.argmax(dim=1)[0].cpu().numpy().astype(np.uint8)
        ms = int((time.time() - t0) * 1000)

        total_pixels = float(mask.size)
        class_stats = []
        for cid in [1, 2, 3]:
            cname = self.citrus_classes[cid]
            cmask = mask == cid
            pixel_count = int(cmask.sum())
            coverage = (pixel_count * 100.0) / total_pixels
            mean_prob = float(probs[cid][cmask].mean()) if pixel_count > 0 else 0.0
            class_stats.append((cid, cname, pixel_count, coverage, mean_prob))

        class_stats.sort(key=lambda x: x[2], reverse=True)
        dom_cid, dom_code, dom_pixels, dom_cov, dom_prob = class_stats[0]

        bounding_boxes: List[Dict[str, Any]] = []
        if dom_cov < 0.35:
            top_code = "Healthy"
            bg_prob = float(probs[0][mask == 0].mean()) if (mask == 0).any() else 0.90
            raw_prob = min(0.99, max(0.75, bg_prob))
            is_uncertain = False
        else:
            top_code = dom_code
            raw_prob = min(0.99, max(0.55, dom_prob))
            is_uncertain = bool(raw_prob < 0.65)
            # Extract genuine lesion bounding box from the segmentation mask
            for cid, cname, pcount, cov, mprob in class_stats:
                if cov >= 0.35:
                    ys, xs = np.where(mask == cid)
                    if len(xs) > 0 and len(ys) > 0:
                        x1 = float(xs.min()) / size * 100.0
                        y1 = float(ys.min()) / size * 100.0
                        x2 = float(xs.max()) / size * 100.0
                        y2 = float(ys.max()) / size * 100.0
                        bounding_boxes.append({
                            "x": round(x1, 1),
                            "y": round(y1, 1),
                            "w": round(max(4.0, x2 - x1), 1),
                            "h": round(max(4.0, y2 - y1), 1),
                            "label": f"{CITRUS_META_MAP[cname]['diseaseName']} ({cov:.1f}% area)",
                            "confidence": round(mprob * 100.0, 1),
                        })

        meta = CITRUS_META_MAP[top_code]
        top_predictions = []
        if top_code == "Healthy":
            top_predictions.append({
                "class_id": 0,
                "classId": 0,
                "label": "Healthy",
                "crop": "Citrus",
                "diseaseName": CITRUS_META_MAP["Healthy"]["diseaseName"],
                "confidence": round(raw_prob * 100.0, 2),
                "probability": round(raw_prob * 100.0, 2),
                "prob": round(raw_prob * 100.0, 2),
            })
        for cid, cname, pcount, cov, mprob in class_stats:
            if pcount > 0 or len(top_predictions) < 3:
                c_meta = CITRUS_META_MAP[cname]
                score = round(mprob * 100.0, 2) if pcount > 0 else round(float(probs[cid].max()) * 100.0, 2)
                top_predictions.append({
                    "class_id": cid,
                    "classId": cid,
                    "label": cname,
                    "crop": "Citrus",
                    "diseaseName": f"{c_meta['diseaseName']} ({cov:.1f}% leaf area)",
                    "confidence": score,
                    "probability": score,
                    "prob": score,
                })

        return self._build_classification_response(
            top_label=meta["diseaseName"],
            raw_prob=raw_prob,
            top_predictions=top_predictions[:4],
            is_uncertain=is_uncertain,
            inference_ms=ms,
            model_version="colab-citrus-segformer-mit-b0",
            bounding_boxes=bounding_boxes,
            custom_meta=meta,
        )

    def _predict_plantvillage_38(
        self,
        img: Image.Image,
        crop_target: str = "",
        preferred_category: str = "",
    ) -> Dict[str, Any]:
        t0 = time.time()
        resized = img.resize((224, 224), Image.Resampling.BILINEAR)
        arr = np.expand_dims(np.array(resized, dtype=np.float32), axis=0)
        probs = np.asarray(self.pv_model.predict(arr, verbose=0)[0], dtype=np.float32)
        ms = int((time.time() - t0) * 1000)

        matching_indices = []
        if crop_target:
            for idx_str, lbl in self.pv_labels.items():
                m = HF_CLASS_METADATA.get(lbl, {})
                c_name = m.get("crop", "").lower()
                if crop_target in c_name or crop_target in lbl.lower():
                    matching_indices.append(int(idx_str))
        elif preferred_category in ["fruits", "leaves", "vegetables"]:
            for idx_str, lbl in self.pv_labels.items():
                m = HF_CLASS_METADATA.get(lbl, {})
                if m.get("category", "") == preferred_category:
                    matching_indices.append(int(idx_str))

        if matching_indices:
            sub_probs = probs[matching_indices]
            sub_sum = float(np.sum(sub_probs))
            if sub_sum > 0:
                sub_probs = sub_probs / sub_sum
            sub_sorted = np.argsort(sub_probs)[::-1]
            top_idx = matching_indices[int(sub_sorted[0])]
            raw_prob = float(sub_probs[int(sub_sorted[0])])
            second_prob = float(sub_probs[int(sub_sorted[1])]) if len(sub_sorted) > 1 else 0.0
            ranked = [(matching_indices[int(i)], float(sub_probs[int(i)])) for i in sub_sorted[:5]]
        else:
            sorted_idx = np.argsort(probs)[::-1]
            top_idx = int(sorted_idx[0])
            raw_prob = float(probs[top_idx])
            second_prob = float(probs[int(sorted_idx[1])]) if len(sorted_idx) > 1 else 0.0
            ranked = [(int(i), float(probs[int(i)])) for i in sorted_idx[:5]]

        top_label = self.pv_labels.get(str(top_idx), "Unknown")
        margin = (raw_prob - second_prob) * 100.0
        is_uncertain = bool(raw_prob * 100.0 < 50.0 or margin < 15.0)

        top_predictions = []
        for idx, pval in ranked:
            lbl = self.pv_labels.get(str(idx), "Unknown")
            c_meta = HF_CLASS_METADATA.get(lbl, {})
            conf = round(pval * 100.0, 2)
            top_predictions.append({
                "class_id": idx,
                "classId": idx,
                "label": lbl,
                "crop": c_meta.get("crop", lbl.split(" ")[0]),
                "diseaseName": c_meta.get("diseaseName", lbl),
                "confidence": conf,
                "probability": conf,
                "prob": conf,
            })

        return self._build_classification_response(
            top_label=top_label,
            raw_prob=raw_prob,
            top_predictions=top_predictions,
            is_uncertain=is_uncertain,
            inference_ms=ms,
            model_version="colab-plantvillage-efficientnet-b0",
        )

    def classify_image_bytes(
        self,
        file_bytes: bytes,
        crop_hint: str = "",
        filename: str = "",
        preferred_category: str = "",
    ) -> Optional[Dict[str, Any]]:
        """Route specimen to the user's Colab-trained Apple, Grape, Citrus, or 38-class model."""
        if not self.is_available():
            return None

        try:
            with Image.open(io.BytesIO(file_bytes)) as raw_img:
                img = ImageOps.exif_transpose(raw_img).convert("RGB")

            hint_str = (crop_hint or "").strip().lower()
            fname_str = (filename or "").strip().lower()

            def _has_token(tokens: Tuple[str, ...]) -> Optional[str]:
                for t in tokens:
                    if t in hint_str:
                        return "hint"
                for t in tokens:
                    if t in fname_str:
                        return "file"
                return None

            # 1. Explicit routing to Colab specialist models when crop is specified
            if self.citrus_model and _has_token(("citrus", "orange", "lemon", "nimbu", "santara")):
                return self._predict_citrus_segformer(img)

            if self.grape_model and _has_token(("grape", "angoor")):
                return self._predict_grape(img)

            if self.apple_model and _has_token(("apple", "seb")):
                return self._predict_apple(img)

            # 2. General 38-class PlantVillage EfficientNet-B0 inference (96.81% test acc)
            if self.pv_model is not None:
                crop_target = hint_str
                if not crop_target and fname_str:
                    for kc in ["tomato", "potato", "corn", "peach", "cherry", "strawberry", "pepper", "squash", "blueberry", "raspberry", "soybean"]:
                        if kc in fname_str:
                            crop_target = kc
                            break

                pv_res = self._predict_plantvillage_38(
                    img,
                    crop_target=crop_target,
                    preferred_category=preferred_category,
                )

                # If auto-detected crop matches one of the 3 specialized Colab models, refine with specialist
                detected_crop = pv_res["crop"].lower()
                if detected_crop == "grape" and self.grape_model and pv_res["confidence"] >= 60.0:
                    return self._predict_grape(img)
                if detected_crop == "apple" and self.apple_model and pv_res["confidence"] >= 60.0:
                    if "black rot" not in pv_res["diseaseName"].lower():
                        return self._predict_apple(img)
                if detected_crop in ("orange (citrus)", "citrus", "orange") and self.citrus_model and pv_res["confidence"] >= 60.0:
                    seg_res = self._predict_citrus_segformer(img)
                    if not ("healthy" in seg_res["diseaseName"].lower() and "greening" in pv_res["diseaseName"].lower()):
                        return seg_res

                return pv_res

            return None

        except Exception as err:
            logger.error(f"[ColabModels] Inference error: {err}", exc_info=True)
            return None


colab_model_suite = ColabModelSuite()
