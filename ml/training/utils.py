"""
AgroSense AI - Training Utilities & Seeding
"""

import os
import random
import numpy as np
import torch
from .config import MLConfig

def seed_everything(seed: int = MLConfig.SEED):
    """Ensure fully deterministic execution across python, numpy, and pytorch"""
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
    print(f"[AgroSense ML] Deterministic seed set: {seed}")

def calculate_accuracy(outputs: torch.Tensor, targets: torch.Tensor) -> float:
    """Computes top-1 classification accuracy"""
    with torch.no_grad():
        preds = torch.argmax(outputs, dim=1)
        correct = (preds == targets).sum().item()
        total = targets.size(0)
        return correct / max(1, total)
