"""
AgroSense AI - Neural Model Training Pipeline
Command: python ml/training/train.py [--resume] [--epochs N] [--lr LR]
"""

import sys
import os
import argparse
import time
import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR

# Ensure project root is in python path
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

def train(args):
    seed_everything(MLConfig.SEED)
    device = torch.device(MLConfig.DEVICE)
    print("=" * 65)
    print("  🌾 AgroSense AI - Model Training Engine")
    print(f"  🖥️  Device: {device} | CUDA Available: {torch.cuda.is_available()}")
    print(f"  📦 Batch Size: {args.batch_size} | Epochs: {args.epochs}")
    print(f"  🎯 Target Model Version: {MLConfig.FINE_TUNED_VERSION}")
    print("=" * 65)

    # 1. Prepare Data Loaders
    train_loader, val_loader, _ = get_dataloaders(batch_size=args.batch_size)
    print(f"[AgroSense ML] Train batches: {len(train_loader)} | Val batches: {len(val_loader)}")

    # 2. Build Model, Loss, Optimizer, Scheduler, Scaler
    model = build_model(architecture="mobilenet_v2", num_classes=MLConfig.NUM_CLASSES).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = AdamW(model.parameters(), lr=args.lr, weight_decay=MLConfig.WEIGHT_DECAY)
    scheduler = CosineAnnealingLR(optimizer, T_max=args.epochs, eta_min=1e-6)
    
    scaler = None
    if MLConfig.USE_AMP:
        from torch.cuda.amp import GradScaler
        scaler = GradScaler()

    # 3. Check for Resume
    start_epoch = 0
    best_val_loss = float("inf")
    best_val_acc = 0.0
    history = {"train_loss": [], "train_acc": [], "val_loss": [], "val_acc": []}

    if args.resume:
        start_epoch, best_val_loss, best_val_acc, history = CheckpointManager.load_latest_checkpoint(
            model=model, optimizer=optimizer, scheduler=scheduler, scaler=scaler, device=device
        )

    # 4. Training Loop
    epochs_no_improve = 0
    
    for epoch in range(start_epoch, args.epochs):
        epoch_start = time.time()
        model.train()
        running_loss = 0.0
        running_acc = 0.0
        total_train_samples = 0

        for batch_idx, (images, targets, _) in enumerate(train_loader):
            images, targets = images.to(device), targets.to(device)
            optimizer.zero_grad()

            if scaler:
                with torch.cuda.amp.autocast():
                    outputs = model(images)
                    loss = criterion(outputs, targets)
                scaler.scale(loss).backward()
                scaler.step(optimizer)
                scaler.update()
            else:
                outputs = model(images)
                loss = criterion(outputs, targets)
                loss.backward()
                optimizer.step()

            batch_size = images.size(0)
            running_loss += loss.item() * batch_size
            running_acc += calculate_accuracy(outputs, targets) * batch_size
            total_train_samples += batch_size

        scheduler.step()

        train_epoch_loss = running_loss / max(1, total_train_samples)
        train_epoch_acc = running_acc / max(1, total_train_samples)

        # Validation Step
        model.eval()
        val_running_loss = 0.0
        val_running_acc = 0.0
        total_val_samples = 0

        with torch.no_grad():
            for images, targets, _ in val_loader:
                images, targets = images.to(device), targets.to(device)
                outputs = model(images)
                loss = criterion(outputs, targets)

                batch_size = images.size(0)
                val_running_loss += loss.item() * batch_size
                val_running_acc += calculate_accuracy(outputs, targets) * batch_size
                total_val_samples += batch_size

        val_epoch_loss = val_running_loss / max(1, total_val_samples)
        val_epoch_acc = val_running_acc / max(1, total_val_samples)
        elapsed = time.time() - epoch_start

        # Record History
        history["train_loss"].append(round(train_epoch_loss, 4))
        history["train_acc"].append(round(train_epoch_acc, 4))
        history["val_loss"].append(round(val_epoch_loss, 4))
        history["val_acc"].append(round(val_epoch_acc, 4))

        is_best = val_epoch_loss < best_val_loss
        if is_best:
            best_val_loss = val_epoch_loss
            best_val_acc = val_epoch_acc
            epochs_no_improve = 0
        else:
            epochs_no_improve += 1

        print(
            f"Epoch [{epoch+1:02d}/{args.epochs:02d}] "
            f"Train Loss: {train_epoch_loss:.4f} | Train Acc: {train_epoch_acc*100:.2f}% | "
            f"Val Loss: {val_epoch_loss:.4f} | Val Acc: {val_epoch_acc*100:.2f}% | "
            f"Time: {elapsed:.1f}s {'★ BEST' if is_best else ''}"
        )

        # Save Checkpoint
        CheckpointManager.save_checkpoint(
            epoch=epoch,
            model=model,
            optimizer=optimizer,
            scheduler=scheduler,
            scaler=scaler,
            val_loss=val_epoch_loss,
            val_acc=val_epoch_acc,
            history=history,
            is_best=is_best
        )

        # Early Stopping
        if epochs_no_improve >= MLConfig.PATIENCE:
            print(f"[AgroSense ML] Early stopping triggered after {epochs_no_improve} epochs without improvement.")
            break

    print("=" * 65)
    print(f"  🏁 Training Completed! Best Val Accuracy: {best_val_acc*100:.2f}%")
    print(f"  💾 Best Checkpoint saved to: {MLConfig.BEST_CHECKPOINT}")
    print("=" * 65)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AgroSense AI Model Training Pipeline")
    parser.add_argument("--resume", action="store_true", help="Auto-resume from latest checkpoint")
    parser.add_argument("--epochs", type=int, default=MLConfig.EPOCHS, help="Number of training epochs")
    parser.add_argument("--batch-size", type=int, default=MLConfig.BATCH_SIZE, help="Training batch size")
    parser.add_argument("--lr", type=float, default=MLConfig.LEARNING_RATE, help="Initial learning rate")
    args = parser.parse_args()

    train(args)
