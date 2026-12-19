"""
AgroSense AI - Rigorous Model Evaluation Metrics
Computes:
- Accuracy, Macro Precision, Weighted Precision, Macro Recall, Weighted Recall, Macro F1, Weighted F1
- Per-class metrics
- Top misclassification pairs
"""

import numpy as np
from typing import Dict, Any, List, Tuple
from collections import defaultdict

def compute_classification_metrics(y_true: List[int], y_pred: List[int], class_names: List[str]) -> Dict[str, Any]:
    """
    Computes standard multi-class metrics deterministically without external black-box library dependency.
    """
    num_classes = len(class_names)
    cm = np.zeros((num_classes, num_classes), dtype=int)
    
    for t, p in zip(y_true, y_pred):
        if 0 <= t < num_classes and 0 <= p < num_classes:
            cm[t, p] += 1
            
    total_samples = len(y_true)
    total_correct = sum(cm[i, i] for i in range(num_classes))
    accuracy = total_correct / max(1, total_samples)
    
    per_class = []
    precisions = []
    recalls = []
    f1s = []
    supports = []
    
    for i in range(num_classes):
        tp = cm[i, i]
        fp = sum(cm[j, i] for j in range(num_classes) if j != i)
        fn = sum(cm[i, j] for j in range(num_classes) if j != i)
        support = sum(cm[i, :])
        
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0.0
        
        supports.append(support)
        precisions.append(prec)
        recalls.append(rec)
        f1s.append(f1)
        
        if support > 0 or (tp + fp) > 0:
            per_class.append({
                "class_id": i,
                "class_name": class_names[i],
                "precision": round(prec, 4),
                "recall": round(rec, 4),
                "f1_score": round(f1, 4),
                "support": int(support)
            })
            
    # Macro metrics (unweighted average over classes with support > 0)
    active_indices = [i for i in range(num_classes) if supports[i] > 0]
    if active_indices:
        macro_prec = sum(precisions[i] for i in active_indices) / len(active_indices)
        macro_rec = sum(recalls[i] for i in active_indices) / len(active_indices)
        macro_f1 = sum(f1s[i] for i in active_indices) / len(active_indices)
    else:
        macro_prec, macro_rec, macro_f1 = 0.0, 0.0, 0.0
        
    # Weighted metrics
    total_sup = sum(supports)
    if total_sup > 0:
        weighted_prec = sum(precisions[i] * supports[i] for i in range(num_classes)) / total_sup
        weighted_rec = sum(recalls[i] * supports[i] for i in range(num_classes)) / total_sup
        weighted_f1 = sum(f1s[i] * supports[i] for i in range(num_classes)) / total_sup
    else:
        weighted_prec, weighted_rec, weighted_f1 = 0.0, 0.0, 0.0
        
    # Top misclassification pairs
    misclass_pairs = []
    for i in range(num_classes):
        for j in range(num_classes):
            if i != j and cm[i, j] > 0:
                misclass_pairs.append({
                    "true_class": class_names[i],
                    "predicted_class": class_names[j],
                    "count": int(cm[i, j])
                })
    misclass_pairs.sort(key=lambda x: x["count"], reverse=True)
    
    return {
        "accuracy": round(accuracy, 4),
        "macro_precision": round(macro_prec, 4),
        "macro_recall": round(macro_rec, 4),
        "macro_f1": round(macro_f1, 4),
        "weighted_precision": round(weighted_prec, 4),
        "weighted_recall": round(weighted_rec, 4),
        "weighted_f1": round(weighted_f1, 4),
        "total_test_samples": total_samples,
        "per_class_metrics": per_class,
        "top_misclassifications": misclass_pairs[:5],
        "confusion_matrix": cm.tolist()
    }
