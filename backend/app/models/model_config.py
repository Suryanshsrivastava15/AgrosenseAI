"""
AgroSense AI - Centralized Backend Model Configuration
"""

import os
import json
from typing import Dict, Any, List

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(CURRENT_DIR))

class ModelRegistryConfig:
    # Model Versions
    BASELINE_VERSION = "leaf-b7-v1"
    FINE_TUNED_VERSION = "leaf-b7-v2"
    ACTIVE_VERSION = "leaf-mobilenet-v1"

    # Artifact Paths
    ONNX_MODEL_PATH = os.path.join(CURRENT_DIR, "plant_disease_mobilenet_v2.onnx")
    CONFIG_JSON_PATH = os.path.join(CURRENT_DIR, "plant_disease_config.json")
    PYTORCH_BEST_PATH = os.path.join(PROJECT_ROOT, "ml", "models", "best", "model_best.pth")

    # Image Preprocessing & Normalization
    INPUT_SIZE = (224, 224)
    IMAGE_TYPE_SUPPORTED = ["leaf", "fruit", "vegetable", "field_crop"]
    NORM_MEAN = [0.485, 0.456, 0.406]
    NORM_STD = [0.229, 0.224, 0.225]

    # Uncertainty Thresholds
    UNCERTAINTY_CONF_THRESHOLD = 65.0  # Below 65% triggers uncertainty
    UNCERTAINTY_MARGIN_THRESHOLD = 12.0  # Top1 - Top2 margin < 12% triggers uncertainty

    # Supported Crops in PlantVillage Core Baseline
    BASELINE_CROPS = [
        "Apple", "Blueberry", "Cherry", "Corn", "Grape", "Citrus",
        "Peach", "Bell Pepper", "Potato", "Raspberry", "Soybean",
        "Squash", "Strawberry", "Tomato"
    ]

    # Supported Crops in Extended Real-World Registry
    EXTENDED_CROPS = [
        "Mango", "Papaya", "Guava", "Pomegranate", "Watermelon",
        "Pineapple", "Banana", "Bhindi", "Chilli", "Cauliflower",
        "Cabbage", "Rice", "Wheat", "Cotton", "Cucumber", "Onion"
    ]

    @classmethod
    def get_id2label_mapping(cls) -> Dict[str, str]:
        if os.path.exists(cls.CONFIG_JSON_PATH):
            try:
                with open(cls.CONFIG_JSON_PATH, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data.get("id2label", {})
            except Exception:
                pass
        return {}

model_config = ModelRegistryConfig()
