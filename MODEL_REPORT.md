# 🔬 AgroSense AI — Comprehensive Model Report & Architecture Analysis

**Date:** September 2026  
**Status:** Production & Baseline Audited  
**Frameworks:** PyTorch 2.x, ONNX Runtime, FastAPI  
**Standard:** ICAR & FAO Phytosanitary Compliance  

---

## 1. Executive Summary

AgroSense AI employs a multi-tiered, verifiable computer vision and multimodal intelligence architecture for plant pathology diagnostics:
1. **Academic Frozen Foliar Baseline (`leaf-b7-v1`):** An EfficientNet-B7 deep convolutional backbone trained and validated on the 54,305-image PlantVillage corpus, achieving **94.18% Test Accuracy** and **94.17% Weighted F1**. This baseline is permanently preserved in `reports/plantvillage_baseline_v1.json` and serves as our immutable performance reference.
2. **Edge Realtime ONNX Engine (`leaf-mobilenet-v1`):** A quantized, ultra-low-latency MobileNetV2/V3 engine optimized for low-bandwidth rural edge deployment (2.6 MB footprint, sub-15ms inference latency).
3. **Multimodal Agronomic Intelligence Layer (`gemini-vision`):** High-resolution contextual diagnosis for multi-organ pathology (fruits, stems, tubers) and complex regional co-infections with ICAR-aligned remedial prescriptions.
4. **Honest Architectural Truth:** AgroSense AI classifies plant pathology with verifiable confidence scores, top-3 differential diagnoses, and explicit uncertainty indicators (`uncertain: true` if confidence < 0.50). In accordance with strict computer vision integrity principles, classification models **never fabricate pseudo-bounding boxes**.

---

## 2. Frozen Academic Baseline (`leaf-b7-v1`)

The benchmark metrics below represent the academic gold-standard foliar leaf pathology performance documented in `reports/plantvillage_baseline_v1.json` (SHA-256: `5E86917EB10A2820BDC94F75143882BFB5313AAE0B4DB860060C21AAA3D804BB`).

### 2.1 Specification & Hyperparameters

| Property | Value |
|---|---|
| **Model Version** | `leaf-b7-v1` |
| **Model Identifier** | `PlantVillage_EfficientNetB7_best` |
| **Base Architecture** | EfficientNet-B7 (Pretrained ImageNet-1K) |
| **Input Resolution** | 600 x 600 x 3 |
| **Corpus** | PlantVillage Open Access Repository |
| **Total Images** | 54,305 photographic specimens |
| **Number of Classes** | 38 pathological & healthy classes |
| **Supported Foliar Crops** | 14 crops (Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, Bell Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, Tomato) |
| **Split Breakdown** | Train: 38,013 (70%) \| Validation: 8,146 (15%) \| Test: 8,146 (15%) |
| **Optimizer** | AdamW ($\beta_1=0.9, \beta_2=0.999$, Weight Decay = $1\times 10^{-4}$) |
| **Learning Rate Schedule** | Cosine Annealing with Warm Restarts ($\eta_{min} = 1\times 10^{-6}$) |
| **Batch Size** | 16 (per A100/V100 GPU) |

### 2.2 Preserved Benchmark Performance

| Evaluation Metric | Value |
|---|---|
| **Overall Test Accuracy** | **94.18%** |
| **Weighted Precision** | **94.46%** |
| **Weighted Recall** | **94.18%** |
| **Weighted F1-Score** | **94.17%** |
| **Macro F1-Score** | **93.82%** |

---

## 3. Comparative Architecture Analysis

AgroSense AI evaluated three candidate deep architectures to balance discriminatory power, latency, parameter count, and deployment constraints:

| Architecture | Parameters | Input Dim | CPU Latency | GPU Latency | Model Footprint | Target Environment |
|---|---|---|---|---|---|---|
| **MobileNetV3 / V2** | 3.5M - 5.4M | 224 x 224 | 12 - 25 ms | 2 - 4 ms | **2.6 MB (ONNX)** | Rural smartphones, Raspberry Pi, offline edge |
| **ResNet-50** | 25.6M | 224 x 224 | 75 - 120 ms | 6 - 10 ms | 98 MB (.pth) | Regional edge servers, cooperative hubs |
| **EfficientNet-B7** | 66.3M | 600 x 600 | 850 - 1500 ms | 25 - 45 ms | 256 MB (.pth) | Central cloud inference, high-res pathology |

### Architectural Findings:
1. **Foliar Lesion Resolution:** EfficientNet-B7's 600x600 receptive field is superior at detecting early-stage micro-lesions (e.g., initial bacterial flecks under 2mm) before macroscopic chlorotic halos form.
2. **Edge Throughput:** MobileNet quantized to ONNX delivers over 40 inferences per second on consumer quad-core CPUs without requiring dedicated CUDA hardware, making it ideal for scalable local triage.

---

## 4. Evaluation Suite & Local Metric Analysis

Evaluation is implemented in `ml/evaluation/evaluate.py`, utilizing scikit-learn metrics (`ml/evaluation/metrics.py`) and confusion matrix visualization (`ml/evaluation/confusion_matrix.py`).

### 4.1 Evaluation Outputs
When `evaluate.py` is executed, it deterministically outputs:
1. `reports/classification_report.csv`: Global macro and weighted metrics.
2. `reports/per_class_metrics.csv`: Individual precision, recall, and F1-score per disease class.
3. `reports/baseline_results.json`: Full serialized evaluation payload including per-class metrics, confusion matrices, and top misclassifications.
4. `reports/confusion_matrix.png`: High-resolution 38x38 confusion matrix heatmap.

### 4.2 Known Misclassification Patterns & Pathology Boundaries

Detailed pathology analysis reveals why certain agricultural diseases present misclassification risk:

1. **Serration & Vein Similarity (e.g., Raspberry vs Apple):**
   - *Phenomenon:* Immature or isolated leaves of Apple (*Malus domestica*) and Raspberry (*Rubus idaeus*) share serrated leaf margins and pinnate venation. In the absence of stem context, foliage classification can experience cross-confusion.
2. **Concentric Ring Blights (e.g., Tomato Early Blight vs Potato Early Blight):**
   - *Phenomenon:* Both diseases are caused by the same pathogen (*Alternaria solani*), generating identical concentric "target-board" necrotic rings. Distinguishing between them relies heavily on leaf morphology rather than lesion characteristics.
3. **Bacterial Spot vs Early Fungal Flecks (e.g., Bell Pepper Bacterial Spot vs Cercospora):**
   - *Phenomenon:* In the early necrotic stage, water-soaked bacterial lesions resemble fungal punctate spots before yellow halos differentiate them.
4. **Physiological Chlorosis vs Viral Mosaics:**
   - *Phenomenon:* Severe iron or nitrogen deficiency produces interveinal chlorosis that can be visually conflated with mosaic viruses without chemical leaf-tissue assay.

---

## 5. Input Quality Pre-Flight Checker

To protect the model against out-of-distribution, adversarial, or low-quality farm images, all inputs pass through `backend/app/services/quality_check.py` before inference:

```
Farm Image ──> [Quality Checker] ──┬── FAIL ──> Return 200 with qualityStatus="poor" & warning
                                   │
                                   └── PASS ──> [Ensemble Classifier: PyTorch / ONNX / Gemini]
```

### Pre-Flight Quality Metrics & Thresholds

| Metric | Verification Method | Rejection Threshold | Remediation Guidance to Farmer |
|---|---|---|---|
| **Resolution** | Image dimensions ($W \times H$) | Min dimension < 100 px | "Image is too small for accurate diagnosis. Please take a closer photo." |
| **Blur Index** | Sobel gradient magnitude variance | Variance < 14.0 | "Image appears blurry or out of focus. Hold phone steady." |
| **Under-exposure** | Mean pixel grayscale intensity | Mean brightness < 25.0 | "Image is too dark. Capture in better lighting or enable flash." |
| **Over-exposure** | Mean pixel grayscale intensity | Mean brightness > 235.0 | "Image is overexposed or has direct sunlight glare. Move into diffuse shade." |
| **Non-Plant Blank**| RGB channel standard deviation | Color Std < 9.0 | "Image does not appear to contain plant foliage or crop tissue." |

---

## 6. Uncertainty & Out-of-Distribution Handling

AgroSense AI enforces honest uncertainty signaling:
- **Confidence Thresholding:** If the top-1 predicted confidence is below `0.50`, the API marks `uncertain: true` and appends an explicit farmer disclaimer advising visual confirmation with a local Krishi Vigyan Kendra (KVK) specialist.
- **Ambiguity Margin:** If the difference between top-1 and top-2 class probabilities is less than `0.15`, the scan is flagged as ambiguous, and both candidate hypotheses are displayed with differential management options.
- **Top-3 Differential Predictions:** The system always provides the top-3 predictions with verified scientific pathogen names, enabling human-in-the-loop agronomic review.

---

## 7. Model Training & Fine-Tuning Execution Guide

The ML pipeline is completely modular and reproducible under `ml/training/`:

### 7.1 Cold-Start Training from Scratch
```powershell
# Run deterministic training with checkpoints saved to ml/models/
python ml/training/train.py --epochs 20 --batch-size 16 --lr 1e-4 --num-classes 38
```

### 7.2 Resuming Training from Checkpoint
```powershell
# Seamlessly resumes optimizer state, scheduler, and epoch counter
python ml/training/train.py --resume ml/models/latest/model_latest.pth --epochs 30 --batch-size 16
```

### 7.3 Transfer Learning / Fine-Tuning with Frozen Backbones
```powershell
# Freezes early convolutional feature extractors and trains classification head
python ml/training/fine_tune.py --checkpoint ml/models/best/model_best.pth --freeze-layers 4 --epochs 10 --lr 5e-5
```

### 7.4 Running Rigorous Model Evaluation
```powershell
# Computes precision, recall, F1, and renders confusion matrix
python ml/evaluation/evaluate.py --model-path ml/models/best/model_best.pth
```

### 7.5 Single-Image Offline Inference
```powershell
# Runs standalone inference on test specimen
python ml/inference/predict.py sample_test_images/1_Apple_Scab.jpg
```

---

## 8. Hardware Compatibility & Sizing Recommendations

| Execution Mode | Recommended Hardware | Batch Size | Expected Epoch Time (Full PV Corpus) | Notes |
|---|---|---|---|---|
| **Local CPU (Testing)** | Quad-core Intel/AMD, 8GB RAM | 2 - 4 | ~12 - 18 hours | Uses Intel MKL/OpenMP optimizations (`KMP_DUPLICATE_LIB_OK=TRUE`) |
| **Workstation GPU** | NVIDIA RTX 3060 / 4060 (12GB) | 16 | ~45 - 60 minutes | Optimal for local retraining and fine-tuning |
| **Cloud GPU Instance** | NVIDIA A100 / V100 (40GB/80GB) | 32 - 64 | ~12 - 20 minutes | Full fp16 mixed-precision training |

---

## 9. Model Registry & Checksum Verification

| Model Version | File Path | Format | Checksum (SHA-256) | Status |
|---|---|---|---|---|
| `leaf-b7-v1` | `reports/plantvillage_baseline_v1.json` | JSON Spec | `5E86917EB10A2820BDC94F75143882BFB5313AAE0B4DB860060C21AAA3D804BB` | **Frozen Baseline** |
| `leaf-b7-v2` | `ml/models/best/model_best.pth` | PyTorch | `A80E36A72BE452A2AA789AE66A7637FD6149393F0D2657AC55327558C59A035E` | **Active Best Checkpoint** |
| `leaf-mobilenet-v1` | `backend/app/models/plant_disease_mobilenet_v2.onnx` | ONNX | `40FA4E13B5E555C1A6F3819751400AD6F923A42CF932306042B8EFB53ECA20FC` | **Edge Production Engine** |
