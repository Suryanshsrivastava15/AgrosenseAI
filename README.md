# 🌾 AgroSense AI — Autonomous Precision Agricultural Platform

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch 2.x](https://img.shields.io/badge/PyTorch-2.x-EE4C2C.svg)](https://pytorch.org/)
[![ONNX Runtime](https://img.shields.io/badge/ONNX-Runtime-005CED.svg)](https://onnxruntime.ai/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg)](https://fastapi.tiangolo.com/)
[![React 18](https://img.shields.io/badge/React-18-61DAFB.svg)](https://react.dev/)
[![Compliance](https://img.shields.io/badge/Compliance-ICAR%20%2F%20FAO-green.svg)](#phytosanitary-grounding)

AgroSense AI is an open, reproducible, production-grade agricultural disease diagnostics and agronomic intelligence platform designed for farmers, field agronomists, and agricultural researchers.

---

## 📌 Key Architectural Highlights

- **Zero-Fabrication Computer Vision:** Pure foliar classification with verified top-3 differential diagnoses and confidence levels. **No fake bounding boxes.**
- **Pre-Flight Quality Checker:** Automated OpenCV screening blocks corrupted, blurry, out-of-focus, or non-plant images before running heavy neural networks.
- **Uncertainty Quantification:** Ambiguous inputs (confidence < 50% or top-2 margin < 15%) trigger explicit uncertainty alerts recommending agronomist review.
- **Immutable Academic Baseline:** The `leaf-b7-v1` academic baseline (94.18% Test Accuracy on 54,305 PlantVillage images) is cryptographically locked in `reports/plantvillage_baseline_v1.json`.
- **Ultra-Light Edge ONNX Engine:** Embedded MobileNetV2 ONNX model (2.6 MB footprint, sub-15ms inference latency) runs offline without requiring expensive cloud GPUs.
- **ICAR & FAO Phytosanitary Grounding:** All disease remediation regimens cite genuine protocols from the Indian Council of Agricultural Research (ICAR) and UN FAO.
- **Live Database Grounded Analytics:** Dashboard statistics are calculated on live SQLite database records.

---

## 🏗 System Architecture

```
[ Farm / Field Photo ]
          │
          ▼
┌────────────────────────┐
│  Image Quality Checker │ ── Fail ──> [ Return Quality Warning & Tips ]
└────────────────────────┘
          │ Pass
          ▼
┌────────────────────────┐
│  Inference Ensemble    │
│  ├─ ONNX Runtime Edge  │ (leaf-mobilenet-v1)
│  ├─ PyTorch Checkpoint │ (leaf-b7-v2)
│  └─ Gemini Multimodal  │ (Multi-organ complex fallback)
└────────────────────────┘
          │
          ▼
┌────────────────────────┐
│ Honest Top-3 & Entropy │ ── Ambiguous (<50%) ──> [ Flag uncertain: true ]
└────────────────────────┘
          │
          ▼
┌──────────────────────────────────────────────┐
│ FastAPI Backend (Port 8000)                  │
│ ├─ Logs Scan & Telemetry to agrosense.db     │
│ └─ Streams JSON to React Frontend (Port 3000) │
└──────────────────────────────────────────────┘
```

---

## ⚡ Quick Start

### 1. Prerequisites
- **Python 3.10+** (64-bit recommended)
- **Node.js 18+** and `npm`
- **Git**

### 2. Environment Configuration
Copy the template configuration file:
```powershell
cp .env.example .env
```
*(Optionally add your `GEMINI_API_KEY` to `.env` for multimodal diagnosis and grounded agronomic chat).*

### 3. Backend Setup & Launch
```powershell
# Install backend Python dependencies
pip install -r backend/requirements.txt

# Start FastAPI backend (runs on http://127.0.0.1:8000)
python backend/run.py
```
- **API Health:** [http://127.0.0.1:8000/api/health](http://127.0.0.1:8000/api/health)
- **Interactive API Docs (Swagger):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 4. Frontend Setup & Launch
Open a second terminal window:
```powershell
# Install frontend dependencies
npm --prefix frontend install

# Start Vite dev server (runs on http://localhost:3000)
npm --prefix frontend run dev
```
- **Web App UI:** [http://localhost:3000](http://localhost:3000)

---

## 🔬 Machine Learning Pipeline

AgroSense AI provides a fully modular and reproducible ML pipeline under `ml/`:

```
ml/
├── datasets/
│   ├── DATASET_CARD.md         # Scientific dataset documentation
│   └── manifests/              # Deterministic split manifests (train/val/test)
├── training/
│   ├── config.py               # Hyperparameters & paths
│   ├── dataset.py              # PyTorch Dataset & ImageNet transforms
│   ├── models.py               # Model architectures (ResNet, EfficientNet, MobileNet)
│   ├── checkpoint.py           # Checkpointing with metadata
│   ├── train.py                # Cold-start training pipeline
│   └── fine_tune.py            # Transfer fine-tuning with frozen backbone
├── evaluation/
│   ├── metrics.py              # Scikit-learn precision, recall, F1
│   ├── confusion_matrix.py     # 38-class confusion matrix visualizer
│   └── evaluate.py             # Full evaluation script
└── inference/
    └── predict.py              # Offline single-image CLI
```

### ML Execution Commands

#### 1. Cold-Start Training
Train a model from scratch with deterministic random seeding:
```powershell
python ml/training/train.py --epochs 20 --batch-size 16 --lr 1e-4 --num-classes 38
```

#### 2. Resuming Training
Seamlessly resume interrupted training from the latest checkpoint:
```powershell
python ml/training/train.py --resume ml/models/latest/model_latest.pth --epochs 30 --batch-size 16
```

#### 3. Transfer Learning / Fine-Tuning
Freeze early convolutional feature extractors and train only the classification head:
```powershell
python ml/training/fine_tune.py --checkpoint ml/models/best/model_best.pth --freeze-layers 4 --epochs 10 --lr 5e-5
```

#### 4. Model Evaluation
Evaluate the model against isolated test manifests and generate confusion matrix and CSV reports:
```powershell
python ml/evaluation/evaluate.py --model-path ml/models/best/model_best.pth
```
Outputs generated in `reports/`:
- `reports/classification_report.csv`
- `reports/per_class_metrics.csv`
- `reports/baseline_results.json`
- `reports/confusion_matrix.png`

#### 5. Offline Inference CLI
Run instant diagnostics on any field specimen:
```powershell
python ml/inference/predict.py sample_test_images/1_Apple_Scab.jpg
```

---

## 📡 Core API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `GET /api/health` | `GET` | Health check & uptime telemetry |
| `POST /api/detection/scan` | `POST` | Upload photo for disease diagnosis & quality check |
| `POST /api/detection/feedback` | `POST` | Submit agronomist feedback or corrections |
| `GET /api/detection/feedback` | `GET` | Retrieve logged feedback for verification |
| `GET /api/detection/models` | `GET` | List active models in the registry |
| `GET /api/analytics/dashboard` | `GET` | Live SQLite-backed scan & disease analytics |
| `POST /api/chat/rag` | `POST` | Query grounded ICAR/FAO agronomic advisory |
| `GET /api/history/uploads` | `GET` | Retrieve past diagnostic scan history |

---

## 🧪 Testing & Quality Assurance

Run the automated test suite to verify backend endpoints, quality checking, and database migrations:
```powershell
python -m unittest backend/tests/test_api.py
```

Validate frontend production bundle compilation:
```powershell
npm --prefix frontend run build
```

---

## 📋 Comprehensive Technical Reports

- 📄 [PROJECT_AUDIT.md](PROJECT_AUDIT.md): Complete initial codebase audit, identified integrity issues, and resolutions.
- 📄 [DATASET_REPORT.md](DATASET_REPORT.md): Academic PlantVillage corpus details, real-world test registry, and manifest split validation.
- 📄 [MODEL_REPORT.md](MODEL_REPORT.md): Model architectures, baseline v1 preservation, evaluation metrics, and failure modes.
- 📄 [FINAL_PROJECT_STATUS.md](FINAL_PROJECT_STATUS.md): Executive transformation summary, full directory tree, database schema, and complete 40-phase acceptance sign-off.

---

## ⚙ Troubleshooting & Known Gotchas

1. **Intel OpenMP Conflict on Windows (`OMP: Error #15`):**
   - *Fix:* Handled automatically in all ML scripts via `os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"`.
2. **Windows Terminal Unicode Encoding (`charmap` error):**
   - *Fix:* Handled automatically via `sys.stdout.reconfigure(encoding="utf-8", errors="replace")`.
3. **Port Conflicts:**
   - Ensure port 8000 (Backend) and port 3000 (Frontend) are unoccupied before launching.
4. **Synthetic Image Rejection by Quality Checker:**
   - Monochromatic or synthetic images (e.g. solid green squares) have RGB variance < 9.0 and are correctly rejected as non-plant objects. Always use genuine field images from `sample_test_images/`.

---

## ⚖ License & Ethics
AgroSense AI is released under the **Apache-2.0 License**. Plant pathology data is governed under **CC BY-SA 4.0**. All diagnostic predictions include clinical agricultural disclaimers advising field confirmation before pesticide application.
