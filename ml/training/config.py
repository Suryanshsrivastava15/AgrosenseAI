"""
AgroSense AI - Training & Model Hyperparameter Configuration
"""

import os
import torch

class MLConfig:
    # Reproducibility
    SEED = 42
    
    # Model Versions
    BASELINE_VERSION = "leaf-b7-v1"
    FINE_TUNED_VERSION = "leaf-b7-v2"
    ACTIVE_DEPLOYED_VERSION = "leaf-mobilenet-v1"
    
    # Image Input Specs
    IMAGE_SIZE_EFFICIENTNET = (600, 600)
    IMAGE_SIZE_MOBILENET = (224, 224)
    IMAGE_SIZE = (224, 224)  # Default for edge training
    CHANNELS = 3
    
    # Normalization (Standard ImageNet)
    NORM_MEAN = [0.485, 0.456, 0.406]
    NORM_STD = [0.229, 0.224, 0.225]
    
    # Training Parameters
    BATCH_SIZE = 16
    NUM_WORKERS = 0  # Safe default on Windows
    LEARNING_RATE = 1e-4
    WEIGHT_DECAY = 1e-2
    EPOCHS = 10
    PATIENCE = 3  # Early stopping patience
    
    # Fine-Tuning Parameters
    FT_LEARNING_RATE = 2e-5
    FT_EPOCHS = 5
    
    # Hardware & Precision
    DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
    USE_AMP = torch.cuda.is_available()  # Automatic Mixed Precision only on CUDA
    
    # Paths
    PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DATASET_DIR = os.path.join(PROJECT_ROOT, "ml", "datasets")
    MANIFESTS_DIR = os.path.join(DATASET_DIR, "manifests")
    
    TRAIN_MANIFEST = os.path.join(MANIFESTS_DIR, "train.csv")
    VAL_MANIFEST = os.path.join(MANIFESTS_DIR, "validation.csv")
    TEST_MANIFEST = os.path.join(MANIFESTS_DIR, "test.csv")
    
    MODELS_DIR = os.path.join(PROJECT_ROOT, "ml", "models")
    BEST_CHECKPOINT = os.path.join(MODELS_DIR, "best", "model_best.pth")
    LATEST_CHECKPOINT = os.path.join(MODELS_DIR, "latest", "model_latest.pth")
    BASELINE_CHECKPOINT = os.path.join(MODELS_DIR, "baseline", "PlantVillage_EfficientNetB7_best.pth")
    
    REPORTS_DIR = os.path.join(PROJECT_ROOT, "reports")
    
    # Classification Classes (38 PlantVillage Canonical Classes)
    NUM_CLASSES = 38
    CLASS_NAMES = [
        "Apple Scab",
        "Apple with Black Rot",
        "Cedar Apple Rust",
        "Healthy Apple",
        "Healthy Blueberry Plant",
        "Cherry with Powdery Mildew",
        "Healthy Cherry Plant",
        "Corn (Maize) with Cercospora and Gray Leaf Spot",
        "Corn (Maize) with Common Rust",
        "Corn (Maize) with Northern Leaf Blight",
        "Healthy Corn (Maize) Plant",
        "Grape with Black Rot",
        "Grape with Esca (Black Measles)",
        "Grape with Isariopsis Leaf Spot",
        "Healthy Grape Plant",
        "Orange with Citrus Greening",
        "Peach with Bacterial Spot",
        "Healthy Peach Plant",
        "Bell Pepper with Bacterial Spot",
        "Healthy Bell Pepper Plant",
        "Potato with Early Blight",
        "Potato with Late Blight",
        "Healthy Potato Plant",
        "Healthy Raspberry Plant",
        "Healthy Soybean Plant",
        "Squash with Powdery Mildew",
        "Strawberry with Leaf Scorch",
        "Healthy Strawberry Plant",
        "Tomato with Bacterial Spot",
        "Tomato with Early Blight",
        "Tomato with Late Blight",
        "Tomato with Leaf Mold",
        "Tomato with Septoria Leaf Spot",
        "Tomato with Spider Mites or Two-spotted Spider Mite",
        "Tomato with Target Spot",
        "Tomato Yellow Leaf Curl Virus",
        "Tomato Mosaic Virus",
        "Healthy Tomato Plant"
    ]
