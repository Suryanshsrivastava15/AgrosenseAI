"""
AgroSense AI - End-to-End Model Evaluation Pipeline
Command: python ml/evaluation/evaluate.py [--manifest ml/datasets/manifests/test.csv]
"""

import sys
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import csv
import json
import argparse
import numpy as np

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from ml.training.config import MLConfig
from ml.evaluation.metrics import compute_classification_metrics
from ml.evaluation.confusion_matrix import plot_and_save_confusion_matrix
from ml.inference.predict import run_inference

def evaluate_test_set(manifest_path: str = None):
    manifest = manifest_path or MLConfig.TEST_MANIFEST
    print("=" * 65)
    print("  📊 AgroSense AI - Model Evaluation & Reporting Engine")
    print(f"  📑 Test Manifest: {manifest}")
    print("=" * 65)

    if not os.path.exists(manifest):
        print(f"[AgroSense Evaluation] Error: Manifest file not found at {manifest}")
        return

    records = []
    with open(manifest, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)

    print(f"[AgroSense Evaluation] Evaluating {len(records)} test samples...")
    y_true = []
    y_pred = []
    evaluation_log = []

    for idx, rec in enumerate(records):
        img_path = rec["image_path"]
        true_id = int(rec["class_id"]) % MLConfig.NUM_CLASSES
        full_img_path = os.path.join(MLConfig.PROJECT_ROOT, img_path)

        result = run_inference(full_img_path)
        if result.get("status") == "success" and result.get("top_predictions"):
            pred_id = result["top_predictions"][0]["class_id"]
            pred_conf = result["confidence"]
        else:
            pred_id = 0
            pred_conf = 0.0

        y_true.append(true_id)
        y_pred.append(pred_id)
        evaluation_log.append({
            "image": img_path,
            "crop": rec.get("crop", "Unknown"),
            "disease": rec.get("disease", "Unknown"),
            "true_id": true_id,
            "pred_id": pred_id,
            "pred_label": result.get("predicted_disease", "Unknown"),
            "confidence": pred_conf,
            "correct": true_id == pred_id
        })

    # Compute Comprehensive Metrics
    metrics = compute_classification_metrics(y_true, y_pred, MLConfig.CLASS_NAMES)
    
    print("\n" + "=" * 50)
    print("  EVALUATION SUMMARY RESULTS")
    print("=" * 50)
    print(f"  Total Test Samples   : {metrics['total_test_samples']}")
    print(f"  Accuracy             : {metrics['accuracy'] * 100:.2f}%")
    print(f"  Weighted Precision   : {metrics['weighted_precision'] * 100:.2f}%")
    print(f"  Weighted Recall      : {metrics['weighted_recall'] * 100:.2f}%")
    print(f"  Weighted F1-Score    : {metrics['weighted_f1'] * 100:.2f}%")
    print(f"  Macro F1-Score       : {metrics['macro_f1'] * 100:.2f}%")
    print("=" * 50)

    # 1. Save per-class metrics CSV
    per_class_csv = os.path.join(MLConfig.REPORTS_DIR, "per_class_metrics.csv")
    with open(per_class_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["class_id", "class_name", "precision", "recall", "f1_score", "support"])
        writer.writeheader()
        writer.writerows(metrics["per_class_metrics"])
    print(f"[AgroSense Evaluation] Exported: {per_class_csv}")

    # 2. Save classification report CSV
    clf_report_csv = os.path.join(MLConfig.REPORTS_DIR, "classification_report.csv")
    with open(clf_report_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Metric", "Value"])
        writer.writerow(["Total Test Samples", metrics["total_test_samples"]])
        writer.writerow(["Accuracy", metrics["accuracy"]])
        writer.writerow(["Weighted Precision", metrics["weighted_precision"]])
        writer.writerow(["Weighted Recall", metrics["weighted_recall"]])
        writer.writerow(["Weighted F1", metrics["weighted_f1"]])
        writer.writerow(["Macro Precision", metrics["macro_precision"]])
        writer.writerow(["Macro Recall", metrics["macro_recall"]])
        writer.writerow(["Macro F1", metrics["macro_f1"]])
    print(f"[AgroSense Evaluation] Exported: {clf_report_csv}")

    # 3. Save baseline_results.json
    results_json = os.path.join(MLConfig.REPORTS_DIR, "baseline_results.json")
    with open(results_json, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    print(f"[AgroSense Evaluation] Exported: {results_json}")

    # 4. Generate and save confusion_matrix.png
    cm_png = os.path.join(MLConfig.REPORTS_DIR, "confusion_matrix.png")
    try:
        plot_and_save_confusion_matrix(metrics["confusion_matrix"], MLConfig.CLASS_NAMES, cm_png)
    except Exception as e:
        print(f"[AgroSense Evaluation] Plotting warning: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate AgroSense AI Model")
    parser.add_argument("--manifest", type=str, default=MLConfig.TEST_MANIFEST, help="Path to test manifest CSV")
    args = parser.parse_args()

    evaluate_test_set(args.manifest)
