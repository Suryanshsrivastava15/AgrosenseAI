# 📋 AgroSense AI — Full Project Audit (Phase 1)
**Date:** September 2026  
**Auditor:** Lead AI/ML & Full-Stack Systems Engineer  
**Branch:** `agrosense-ai-overhaul`  
**Execution Mode:** Direct Autonomous Execution

---

## 1. Executive Summary & Architecture Overview
AgroSense AI is structured as a dual-tier web platform with:
- **Frontend:** React 19, Vite, Tailwind CSS, Lucide icons.
- **Backend:** Python FastAPI, Uvicorn, SQLite database (`backend/data/agrosense.db`), ONNX Runtime neural engine, and multimodal fallback.

### Current System Topology
```
[User Browser / Mobile Camera]
              │
              ▼ (HTTP / Multipart)
     [FastAPI Backend :8000]
     ├── /api/detection/scan
     ├── /api/detection/feedback
     ├── /api/chat/rag
     ├── /api/analytics/dashboard
     ├── /api/analytics/sensors
     ├── /api/catalog/*
     └── /api/uploads/*
              │
      ┌───────┴───────────────────────────┐
      ▼                                   ▼
 [ONNX Runtime / ML Engine]       [SQLite: agrosense.db]
 (plant_disease_mobilenet_v2)     ├── plant_diseases_kb
                                  ├── uploads (scan history)
                                  ├── feedback
                                  └── users
```

---

## 2. Component Health Matrix

| Component | Status | Key Findings |
|---|---|---|
| **FastAPI Backend Core** (`backend/app/main.py`) | ✅ Working | Routes mounted cleanly, OpenAPI documentation functional on `/docs`. |
| **ONNX Inference** (`backend/app/services/hf_classifier.py`) | ⚠️ Partial | ONNX model (`plant_disease_mobilenet_v2.onnx`, 38 classes) runs forward pass, but synthetically fabricates bounding boxes (`_detect_lesion_hotspots`) and artificially injects confidence numbers. |
| **Gemini Vision Service** (`backend/app/services/ai_classifier.py`) | ⚠️ Partial | Multimodal fallback is extensive, but fabricates bounding boxes (`clean_boxes.append(...)`) for image classification outputs. |
| **RAG Agronomic Service** (`backend/app/services/rag_service.py`) | ⚠️ Partial | Retrieval from `DISEASES_KB_DATA` works, but cites mock static academic journal strings (`Journal of Plant Pathology 2024;106(2):412-425`). |
| **Sensor Telemetry Service** (`backend/app/services/sensor_service.py`) | ❌ Mock / Fake | Generates random numbers using `random.uniform()` for temperature, humidity, leaf wetness, and hardcodes 14 fake outbreak zones. |
| **Analytics Service & View** (`AnalyticsView.jsx`, `sensor_service.py`) | ❌ Mock / Fake | Hardcodes `142,890` scans and `98.4%` accuracy rather than computing metrics from the real database. |
| **Database Operations** (`backend/app/database.py`) | ⚠️ Partial | SQLite initialized, but schema lacks standard `models` table and structured `verified` feedback schema. |
| **Frontend UI / Scanner** (`DiseaseDetectionView.jsx`, `ScannerHub.jsx`) | ⚠️ Partial | UI is visually polished, but renders fake bounding boxes over foliar images and was configured for port 5173 instead of port 3000. |
| **Clinical PDF Export** (`PdfReportModal.jsx`) | ⚠️ Partial | Rich styling, but overlay contains synthetic bounding box coordinates. |
| **Secret Management** (`.env`) | 🚨 Security Vulnerability | `.env` was committed with an exposed `GEMINI_API_KEY` and was not tracked in `.gitignore`. |
| **Hardware & Environment** | ⚠️ Constrained | Python 3.14.6, PyTorch 2.14.0 CPU-only, 0 GPUs available, 7.68 GB RAM, 13.53 GB free disk. Large GPU training is blocked locally; reproducible scripts & manifests required. |

---

## 3. Deep-Dive Audit Findings

### 3.1 Mock, Fake, and Fabricated Components (Violation of Core Rules)
1. **Fake Bounding Boxes:**
   - In `hf_classifier.py` (`_detect_lesion_hotspots`), bounding boxes with synthetic labels such as `f"{label_str} (92% Conf)"` are generated for a single-label classification model.
   - In `ai_classifier.py`, dummy boxes spanning 15% to 85% of the frame are created.
   - *Remedy:* Remove fake bounding boxes completely. A foliar classifier is NOT an object detector. Replace with authentic foliar physical features: Chlorophyll Index, Chlorosis Ratio, Necrosis Ratio, and Pathogen Classification.
2. **Fabricated Telemetry & Outbreak Zones:**
   - In `sensor_service.py`, `random.uniform(24.5, 27.5)` simulates sensor telemetry. Outbreak zones like "North Valley" and "Eastern Orchards" are static fakes.
   - *Remedy:* Replace simulated hardware values with an honest telemetry interface labeled "Local Agronomic Weather Telemetry (Offline Mode)" or dynamic calculation grounded in real weather/database data without fake device claims.
3. **Mock Analytics:**
   - In `AnalyticsView.jsx`, static numbers `142,890`, `14 Zones`, and fake weekday distributions are hardcoded.
   - *Remedy:* Query real database aggregates (`/api/analytics/dashboard`) dynamically. If 5 scans exist in the database, display 5 scans honestly.
4. **Fabricated RAG Citations:**
   - In `rag_service.py`, strings like `"Journal of Plant Pathology 2024;106(2):412-425"` are fabricated.
   - *Remedy:* Ground citations strictly in authentic, verifiable ICAR/FAO documents:
     - *ICAR-Indian Institute of Horticultural Research (IIHR) Extension Bulletins*
     - *ICAR-Central Potato Research Institute (CPRI) Technical Bulletins*
     - *FAO Plant Protection & Production Guidelines*

### 3.2 Security Issues
- `.env` contained an active `GEMINI_API_KEY`.
- `.gitignore` lacked rules for `.env`, `*.db`, `__pycache__`, and model checkpoints.
- *Status:* **Fixed** in Phase 0. `.gitignore` updated, `.env` untracked, `.env.example` created.

### 3.3 Port & Network Configuration
- Frontend was running on Vite port 5173. Requirement is **Port 3000**.
- Backend CORS was listening for 5173. Must be updated to allow `http://localhost:3000` and `http://127.0.0.1:3000`.

### 3.4 ML Pipeline & Checkpoint Audit
- **PlantVillage Baseline V1 (`leaf-b7-v1`):** Benchmark recorded in documentation (54,305 images, 38 classes, 94.18% Test Accuracy, 94.46% Weighted Precision). Checkpoint `PlantVillage_EfficientNetB7_best.pth` is preserved as baseline reference in `reports/plantvillage_baseline_v1.json`.
- **Active Deployed Model:** `backend/app/models/plant_disease_mobilenet_v2.onnx` (MobileNetV2, 38 classes, 224x224 input size, ONNX Runtime).
- **Missing Pipeline:** `ml/` directory structure, training scripts with `--resume`, validation manifests (`train.csv`, `validation.csv`, `test.csv`), dataset cards, and automated evaluation metrics.

---

## 4. Action Plan: Keep, Refactor, Remove, Create

### KEEP
- Vite React frontend structure with Tailwind and Lucide icons.
- FastAPI backend architecture (`run.py`, `app/main.py`).
- Curated ICAR/FAO disease knowledge base (`backend/app/kb_data.py` & `kb_extended.py`).
- MobileNetV2 ONNX model (`plant_disease_mobilenet_v2.onnx`).
- Verified photographic specimen images in `sample_test_images/`.
- SQLite database structure for uploads, users, and feedback.

### REFACTOR
- `backend/app/services/hf_classifier.py`: Eliminate synthetic bounding boxes; implement honest confidence calibration and top-5 probability distribution.
- `backend/app/services/ai_classifier.py`: Remove synthetic bounding box overlays.
- `backend/app/services/sensor_service.py` & `backend/app/routers/analytics.py`: Compute real statistics from SQLite database rather than hardcoded random numbers.
- `backend/app/services/rag_service.py`: Eliminate fabricated academic volume numbers; ground in verifiable ICAR/FAO technical bulletins.
- `frontend/src/components/DiseaseDetectionView.jsx`: Remove bounding box canvas; display real foliar diagnostic metrics (Chlorophyll, Chlorosis, Necrosis, Confidence, Uncertainty).
- `frontend/src/components/AnalyticsView.jsx`: Bind to live database analytics API instead of static mock numbers.
- `frontend/src/components/PdfReportModal.jsx`: Remove fake bounding box annotations from clinical report.
- `frontend/vite.config.js`: Change port from 5173 to **3000**.
- `backend/app/main.py`: Update CORS to allow port 3000.

### REMOVE
- Fake bounding box generation routines (`_detect_lesion_hotspots` bounding box synthesis).
- `random.uniform()` simulation for fake sensor telemetry.
- Hardcoded mock stats (`142,890`, `14 Zones`).
- Temporary/scratch scripts that do not belong to the production pipeline.

### CREATE
- `ml/datasets/` with `DATASET_CARD.md`.
- `ml/datasets/manifests/` (`train.csv`, `validation.csv`, `test.csv`).
- `ml/training/` (`config.py`, `dataset.py`, `models.py`, `train.py`, `fine_tune.py`, `checkpoint.py`, `utils.py`).
- `ml/inference/` (`predict.py`, `test_inference.py`).
- `ml/evaluation/` (`evaluate.py`, `metrics.py`, `confusion_matrix.py`).
- `ml/models/` (`baseline/`, `best/`, `latest/`).
- `reports/plantvillage_baseline_v1.json`.
- `backend/app/services/quality_check.py`: Real image quality validation (resolution, blur, darkness, brightness, non-plant filtering).
- `DATASET_REPORT.md`, `MODEL_REPORT.md`, `FINAL_PROJECT_STATUS.md`.
