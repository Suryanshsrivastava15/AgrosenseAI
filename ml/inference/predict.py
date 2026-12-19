"""
AgroSense AI - Command-Line Image Inference Tool
Command: python ml/inference/predict.py --image <path_to_image> [--model-version <ver>]
"""

import sys
import os
import argparse
import json
import numpy as np
from PIL import Image, ImageOps

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from ml.training.config import MLConfig

def run_inference(image_path: str, model_version: str = None) -> dict:
    if not os.path.exists(image_path):
        return {
            "error": f"Image file not found: {image_path}",
            "status": "failed"
        }
        
    # Check if ONNX model is available
    onnx_path = os.path.join(project_root, "backend", "app", "models", "plant_disease_mobilenet_v2.onnx")
    config_path = os.path.join(project_root, "backend", "app", "models", "plant_disease_config.json")
    
    if not os.path.exists(onnx_path) or not os.path.exists(config_path):
        return {
            "error": "ONNX Model artifact or configuration file missing.",
            "status": "failed"
        }
        
    import onnxruntime as ort
    
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    id2label = cfg.get("id2label", {})
    
    # Load and preprocess image
    with Image.open(image_path) as raw_img:
        img = ImageOps.exif_transpose(raw_img).convert("RGB")
        img_resized = img.resize((224, 224), Image.Resampling.LANCZOS)
        
        arr = np.array(img_resized, dtype=np.float32) / 255.0
        mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
        std = np.array([0.229, 0.224, 0.225], dtype=np.float32)
        norm_arr = (arr - mean) / std
        input_tensor = np.expand_dims(norm_arr.transpose(2, 0, 1), axis=0).astype(np.float32)
        
    session = ort.InferenceSession(onnx_path, providers=["CPUExecutionProvider"])
    input_name = session.get_inputs()[0].name
    outputs = session.run(None, {input_name: input_tensor})
    logits = outputs[0][0]
    
    # Softmax
    exp_logits = np.exp(logits - np.max(logits))
    probs = exp_logits / np.sum(exp_logits)
    
    top_idx = int(np.argmax(probs))
    raw_conf = float(probs[top_idx])
    label_name = id2label.get(str(top_idx), "Unknown Condition")
    
    # Crop extraction
    crop_name = label_name.split(" ")[0] if " " in label_name else "Foliage"
    is_healthy = "healthy" in label_name.lower()
    
    # Uncertainty Thresholding: if confidence < 0.65 or top2 margin < 0.15
    sorted_probs = np.sort(probs)[::-1]
    margin = sorted_probs[0] - sorted_probs[1] if len(sorted_probs) > 1 else 1.0
    is_uncertain = bool(raw_conf < 0.65 or margin < 0.12)
    
    # Top 5 predictions
    top5_idx = np.argsort(probs)[::-1][:5]
    top_predictions = [
        {
            "class_id": int(i),
            "label": id2label.get(str(i), "Unknown"),
            "probability": round(float(probs[i]), 4)
        }
        for i in top5_idx
    ]
    
    result = {
        "crop": crop_name,
        "image_type": "leaf",
        "predicted_disease": label_name,
        "healthy": is_healthy,
        "confidence": round(raw_conf, 4),
        "uncertain": is_uncertain,
        "top_predictions": top_predictions,
        "model_version": model_version or MLConfig.ACTIVE_DEPLOYED_VERSION,
        "status": "success"
    }
    
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AgroSense AI Image Inference")
    parser.add_argument("--image", type=str, required=True, help="Path to input image")
    parser.add_argument("--model-version", type=str, default="leaf-mobilenet-v1", help="Model version identifier")
    args = parser.parse_args()

    res = run_inference(args.image, args.model_version)
    print(json.dumps(res, indent=2))
