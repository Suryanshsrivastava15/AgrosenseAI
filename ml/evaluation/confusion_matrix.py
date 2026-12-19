"""
AgroSense AI - Confusion Matrix Visualization Tool
Saves confusion matrix as confusion_matrix.png in reports/
"""

import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import numpy as np
import matplotlib
matplotlib.use("Agg")  # Non-interactive headless backend
import matplotlib.pyplot as plt

def plot_and_save_confusion_matrix(cm_data: list, class_names: list, output_path: str):
    cm = np.array(cm_data)
    # Filter to active classes with at least one sample
    active_idx = [i for i in range(len(class_names)) if np.sum(cm[i, :]) > 0 or np.sum(cm[:, i]) > 0]
    if not active_idx:
        active_idx = list(range(min(5, len(class_names))))
        
    sub_cm = cm[np.ix_(active_idx, active_idx)]
    sub_labels = [class_names[i] for i in active_idx]
    
    plt.figure(figsize=(10, 8))
    plt.imshow(sub_cm, interpolation="nearest", cmap=plt.cm.Greens)
    plt.title("AgroSense AI - Test Set Confusion Matrix", fontsize=14, pad=15)
    plt.colorbar()
    
    tick_marks = np.arange(len(sub_labels))
    plt.xticks(tick_marks, sub_labels, rotation=45, ha="right", fontsize=9)
    plt.yticks(tick_marks, sub_labels, fontsize=9)
    
    thresh = sub_cm.max() / 2.0 if sub_cm.max() > 0 else 1.0
    for i in range(sub_cm.shape[0]):
        for j in range(sub_cm.shape[1]):
            val = sub_cm[i, j]
            if val > 0:
                plt.text(j, i, format(val, "d"),
                         ha="center", va="center",
                         color="white" if val > thresh else "black",
                         fontsize=10, fontweight="bold")
                
    plt.ylabel("True Pathological Class", fontsize=11)
    plt.xlabel("Predicted Pathological Class", fontsize=11)
    plt.tight_layout()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=200)
    plt.close()
    print(f"[AgroSense Evaluation] Saved confusion matrix visualization to: {output_path}")
