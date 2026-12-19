"""
AgroSense AI - Dataset Loader & Preprocessing Pipeline
Reads manifests (train.csv, validation.csv, test.csv) and generates PyTorch DataLoader batches.
"""

import os
import csv
import torch
from torch.utils.data import Dataset, DataLoader
from PIL import Image, ImageOps
import numpy as np
from .config import MLConfig

class PlantPathologyDataset(Dataset):
    def __init__(self, manifest_csv: str, is_train: bool = False, image_size=None):
        self.is_train = is_train
        self.image_size = image_size or MLConfig.IMAGE_SIZE
        self.records = []
        
        if os.path.exists(manifest_csv):
            with open(manifest_csv, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    self.records.append(row)
        else:
            print(f"[AgroSense Dataset] Warning: Manifest file not found: {manifest_csv}")

    def __len__(self):
        return len(self.records)

    def _transform_image(self, img: Image.Image) -> torch.Tensor:
        """
        Pure PIL/NumPy transforms with ImageNet standardization.
        Supports data augmentation during training.
        """
        img = ImageOps.exif_transpose(img).convert("RGB")
        
        # Training Augmentation
        if self.is_train:
            # Random Horizontal Flip
            if np.random.rand() > 0.5:
                img = img.transpose(Image.FLIP_LEFT_RIGHT)
            # Random Rotation (-15 to +15 deg)
            if np.random.rand() > 0.5:
                angle = float(np.random.uniform(-15, 15))
                img = img.rotate(angle, resample=Image.BILINEAR)
                
        # Resize with high quality Lanczos filter
        img = img.resize(self.image_size, Image.Resampling.LANCZOS)
        
        # Convert to NumPy array in range [0, 1]
        arr = np.array(img, dtype=np.float32) / 255.0
        
        # Normalize with ImageNet mean and std
        mean = np.array(MLConfig.NORM_MEAN, dtype=np.float32)
        std = np.array(MLConfig.NORM_STD, dtype=np.float32)
        arr = (arr - mean) / std
        
        # Transpose from (H, W, C) to PyTorch (C, H, W)
        tensor = torch.from_numpy(arr.transpose(2, 0, 1)).float()
        return tensor

    def __getitem__(self, idx: int):
        rec = self.records[idx]
        img_rel_path = rec["image_path"]
        
        # Resolve full path relative to project root
        full_path = os.path.join(MLConfig.PROJECT_ROOT, img_rel_path)
        if not os.path.exists(full_path):
            # Try direct relative path
            full_path = os.path.abspath(img_rel_path)
            
        try:
            with Image.open(full_path) as raw_img:
                tensor_img = self._transform_image(raw_img)
        except Exception as e:
            # Return neutral blank tensor if image corrupted
            print(f"[AgroSense Dataset] Corrupted image at {full_path}: {e}")
            tensor_img = torch.zeros((MLConfig.CHANNELS, self.image_size[0], self.image_size[1]), dtype=torch.float32)

        # Parse class ID (modulo 38 to ensure valid label index)
        class_id = int(rec.get("class_id", 0)) % MLConfig.NUM_CLASSES
        target = torch.tensor(class_id, dtype=torch.long)
        
        return tensor_img, target, rec

def get_dataloaders(batch_size: int = None):
    bs = batch_size or MLConfig.BATCH_SIZE
    
    train_ds = PlantPathologyDataset(MLConfig.TRAIN_MANIFEST, is_train=True)
    val_ds = PlantPathologyDataset(MLConfig.VAL_MANIFEST, is_train=False)
    test_ds = PlantPathologyDataset(MLConfig.TEST_MANIFEST, is_train=False)
    
    train_loader = DataLoader(train_ds, batch_size=bs, shuffle=True, num_workers=MLConfig.NUM_WORKERS)
    val_loader = DataLoader(val_ds, batch_size=bs, shuffle=False, num_workers=MLConfig.NUM_WORKERS)
    test_loader = DataLoader(test_ds, batch_size=bs, shuffle=False, num_workers=MLConfig.NUM_WORKERS)
    
    return train_loader, val_loader, test_loader
