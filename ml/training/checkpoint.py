"""
AgroSense AI - Training Checkpoint & Auto-Resume Manager
Saves model weights, optimizer state, scheduler state, scaler state, epoch, best metrics, and training history.
"""

import os
import torch
from typing import Dict, Any, Optional, Tuple
from .config import MLConfig

class CheckpointManager:
    @staticmethod
    def save_checkpoint(
        epoch: int,
        model: torch.nn.Module,
        optimizer: torch.optim.Optimizer,
        scheduler: Any,
        scaler: Any,
        val_loss: float,
        val_acc: float,
        history: Dict[str, list],
        is_best: bool = False
    ):
        os.makedirs(os.path.dirname(MLConfig.BEST_CHECKPOINT), exist_ok=True)
        os.makedirs(os.path.dirname(MLConfig.LATEST_CHECKPOINT), exist_ok=True)
        
        state = {
            "epoch": epoch,
            "model_version": MLConfig.FINE_TUNED_VERSION,
            "state_dict": model.state_dict(),
            "optimizer": optimizer.state_dict() if optimizer else None,
            "scheduler": scheduler.state_dict() if scheduler else None,
            "scaler": scaler.state_dict() if scaler and hasattr(scaler, "state_dict") else None,
            "val_loss": float(val_loss),
            "val_acc": float(val_acc),
            "history": history
        }
        
        # Always save latest
        torch.save(state, MLConfig.LATEST_CHECKPOINT)
        print(f"[AgroSense Checkpoint] Saved latest checkpoint (Epoch {epoch}) to {MLConfig.LATEST_CHECKPOINT}")
        
        # Save best if flagged
        if is_best:
            torch.save(state, MLConfig.BEST_CHECKPOINT)
            print(f"[AgroSense Checkpoint] ★ Saved new best model (Val Acc: {val_acc*100:.2f}%) to {MLConfig.BEST_CHECKPOINT}")

    @staticmethod
    def load_latest_checkpoint(
        model: torch.nn.Module,
        optimizer: Optional[torch.optim.Optimizer] = None,
        scheduler: Optional[Any] = None,
        scaler: Optional[Any] = None,
        device: str = "cpu"
    ) -> Tuple[int, float, float, Dict[str, list]]:
        """
        Loads the latest checkpoint to resume training seamlessly without restarting from epoch 0.
        Returns: (start_epoch, best_val_loss, best_val_acc, history)
        """
        if not os.path.exists(MLConfig.LATEST_CHECKPOINT):
            print("[AgroSense Checkpoint] No latest checkpoint found. Starting from Epoch 0.")
            return 0, float("inf"), 0.0, {"train_loss": [], "train_acc": [], "val_loss": [], "val_acc": []}
            
        print(f"[AgroSense Checkpoint] Auto-resuming from: {MLConfig.LATEST_CHECKPOINT}")
        checkpoint = torch.load(MLConfig.LATEST_CHECKPOINT, map_location=device)
        
        model.load_state_dict(checkpoint["state_dict"])
        
        if optimizer and checkpoint.get("optimizer"):
            try:
                optimizer.load_state_dict(checkpoint["optimizer"])
            except Exception as e:
                print(f"[AgroSense Checkpoint] Warning: could not restore optimizer: {e}")
                
        if scheduler and checkpoint.get("scheduler"):
            try:
                scheduler.load_state_dict(checkpoint["scheduler"])
            except Exception as e:
                print(f"[AgroSense Checkpoint] Warning: could not restore scheduler: {e}")
                
        if scaler and checkpoint.get("scaler") and hasattr(scaler, "load_state_dict"):
            try:
                scaler.load_state_dict(checkpoint["scaler"])
            except Exception:
                pass
                
        start_epoch = checkpoint["epoch"] + 1
        val_loss = checkpoint.get("val_loss", float("inf"))
        val_acc = checkpoint.get("val_acc", 0.0)
        history = checkpoint.get("history", {"train_loss": [], "train_acc": [], "val_loss": [], "val_acc": []})
        
        print(f"[AgroSense Checkpoint] Successfully resumed at Epoch {start_epoch}. Prior best acc: {val_acc*100:.2f}%")
        return start_epoch, val_loss, val_acc, history
