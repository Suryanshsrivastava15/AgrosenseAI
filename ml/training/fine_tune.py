
"""
AgroSense AI - Controlled Model Fine-Tuning Pipeline
Command: python ml/training/fine_tune.py [--epochs N] [--lr LR]
"""

import sys
import os
import argparse
import time
import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from ml.training.config import MLConfig
from ml.training.utils import seed_everything, calculate_accuracy
from ml.training.dataset import get_dataloaders
from ml.training.models import build_model
from ml.training.checkpoint import CheckpointManager

def fine_tune(args):
    seed_everything(MLConfig.SEED)
    device = torch.device(MLConfig.DEVICE)
    print("=" * 65)
    print("  🌿 AgroSense AI - Model Fine-Tuning Pipeline")
    print(f"  🖥️  Device: {device} | Learning Rate: {args.lr}")
    print(f"  🎯 Base Checkpoint: {MLConfig.BEST_CHECKPOINT if os.path.exists(MLConfig.BEST_CHECKPOINT) else 'Fresh Initialized'}")
    print("=" * 65)

    train_loader, val_loader, _ = get_dataloaders(batch_size=args.batch_size)
    model = build_model(architecture="mobilenet_v2", num_classes=MLConfig.NUM_CLASSES).to(device)

    # Load weights from best checkpoint if available
    if os.path.exists(MLConfig.BEST_CHECKPOINT):
        print(f"[AgroSense Fine-Tune] Loading base weights from {MLConfig.BEST_CHECKPOINT}")
        ckpt = torch.load(MLConfig.BEST_CHECKPOINT, map_location=device)
        model.load_state_dict(ckpt["state_dict"])
    else:
        print("[AgroSense Fine-Tune] No best checkpoint found, fine-tuning from initialized backbone.")

    # Controlled Unfreezing: Freeze early feature layers, keep classifier head and deep features trainable
    for param in model.features[:6].parameters():
        param.requires_grad = False
    print("[AgroSense Fine-Tune] Frozen initial feature extraction stages (0-5) to preserve low-level edge filters.")

    # Freeze BatchNorm running statistics for stability during fine-tuning
    for module in model.modules():
        if isinstance(module, nn.BatchNorm2d):
            module.eval()

    criterion = nn.CrossEntropyLoss()
    trainable_params = [p for p in model.parameters() if p.requires_grad]
    optimizer = AdamW(trainable_params, lr=args.lr, weight_decay=MLConfig.WEIGHT_DECAY)
    scheduler = CosineAnnealingLR(optimizer, T_max=args.epochs, eta_min=1e-7)

    best_val_loss = float("inf")
    best_val_acc = 0.0
    history = {"train_loss": [], "train_acc": [], "val_loss": [], "val_acc": []}

    for epoch in range(args.epochs):
        epoch_start = time.time()
        model.train()
        
        # Maintain BatchNorm in eval mode
        for module in model.modules():
            if isinstance(module, nn.BatchNorm2d):
                module.eval()

        running_loss = 0.0
        running_acc = 0.0
        total_train = 0

        for images, targets, _ in train_loader:
            images, targets = images.to(device), targets.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, targets)
            loss.backward()
            optimizer.step()

            bs = images.size(0)
            running_loss += loss.item() * bs
            running_acc += calculate_accuracy(outputs, targets) * bs
            total_train += bs

        scheduler.step()
        train_loss = running_loss / max(1, total_train)
        train_acc = running_acc / max(1, total_train)

        # Validation
        model.eval()
        val_loss = 0.0
        val_acc = 0.0
        total_val = 0

        with torch.no_grad():
            for images, targets, _ in val_loader:
                images, targets = images.to(device), targets.to(device)
                outputs = model(images)
                loss = criterion(outputs, targets)
                bs = images.size(0)
                val_loss += loss.item() * bs
                val_acc += calculate_accuracy(outputs, targets) * bs
                total_val += bs

        val_loss = val_loss / max(1, total_val)
        val_acc = val_acc / max(1, total_val)
        elapsed = time.time() - epoch_start

        history["train_loss"].append(round(train_loss, 4))
        history["train_acc"].append(round(train_acc, 4))
        history["val_loss"].append(round(val_loss, 4))
        history["val_acc"].append(round(val_acc, 4))

        is_best = val_loss < best_val_loss
        if is_best:
            best_val_loss = val_loss
            best_val_acc = val_acc

        print(
            f"FT Epoch [{epoch+1:02d}/{args.epochs:02d}] "
            f"Loss: {train_loss:.4f} | Acc: {train_acc*100:.2f}% | "
            f"Val Loss: {val_loss:.4f} | Val Acc: {val_acc*100:.2f}% | "
            f"Time: {elapsed:.1f}s {'★ BEST' if is_best else ''}"
        )

        CheckpointManager.save_checkpoint(
            epoch=epoch,
            model=model,
            optimizer=optimizer,
            scheduler=scheduler,
            scaler=None,
            val_loss=val_loss,
            val_acc=val_acc,
            history=history,
            is_best=is_best
        )

    print("=" * 65)
    print(f"  🏁 Fine-Tuning Completed! Best Val Accuracy: {best_val_acc*100:.2f}%")
    print("=" * 65)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AgroSense AI Model Fine-Tuning")
    parser.add_argument("--epochs", type=int, default=MLConfig.FT_EPOCHS, help="Fine-tuning epochs")
    parser.add_argument("--batch-size", type=int, default=MLConfig.BATCH_SIZE, help="Batch size")
    parser.add_argument("--lr", type=float, default=MLConfig.FT_LEARNING_RATE, help="Fine-tuning learning rate")
    args = parser.parse_args()

    fine_tune(args)
