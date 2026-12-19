# AgroSense AI — Scanner Real Inference Audit & Verification Report

**Audit Date:** September 30, 2026  
**Auditor:** Lead AI/ML & Computer Vision Engineer  
**Model In Production:** `leaf-mobilenet-v1` (`backend/app/models/plant_disease_mobilenet_v2.onnx`)  
**Architecture:** MobileNetV2 (38 botanical pathology classes)  
**Input Dimensions:** `(1, 3, 224, 224)` RGB, ImageNet normalization (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`)  
**Backend:** FastAPI on `http://127.0.0.1:8000`  
**Frontend:** React + Vite on `http://localhost:3000`  

---

## 1. Executive Summary

A comprehensive, end-to-end audit was conducted across the scanner pipeline to eradicate all hardcoded, preset, or mocked "Tomato → Early Blight" data. 

### Root Causes Identified & Eliminated:
1. **Frontend Default State:** `DiseaseDetectionView.jsx` and `ScannerHub.jsx` previously initialized `currentScanData` / `currentScan` with `sampleScans[0]` (hardcoded Tomato Early Blight @ 92%). If a user visited the page or an upload failed, it displayed Tomato Early Blight.
   - *Fix:* State now initializes to `null`. An empty/clean upload studio is displayed until a real specimen is uploaded.
2. **Frontend Silent Fallback Catch Blocks:** Previously, when a scan request failed or timed out, a `FileReader` generated a fake scan with `sampleScans[0].remedies` and fake `boundingBoxes: [{ x: 25, y: 25, w: 35, h: 35, label: 'Foliar Feature' }]`.
   - *Fix:* Catch blocks now capture errors honestly, display a dedicated diagnostic error card with retry/replace buttons, and never substitute mock data.
3. **Backend Fallback in RAG Engine:** In `backend/app/services/ai_classifier.py`, `_retrieve_best_rag_match` defaulted to `DISEASES_KB_MAP.get("tomato_early_blight")` with `confidence = 92.0` if Gemini timed out.
   - *Fix:* Removed hardcoded fallback. If local neural inference is unavailable, an honest error payload (`qualityStatus="error"`, `confidence=0.0`) is returned.
4. **Artificial Category Logit Bias:** In `backend/app/services/hf_classifier.py`, an artificial `+4.0` logit boost was applied to vegetable classes when `category == "vegetables"`, skewing general leaf classifications.
   - *Fix:* Removed logit bias. Raw logits are fed straight to Softmax to yield unadulterated probabilities.
5. **Fabricated Bounding Boxes:** Classification models do not output bounding boxes.
   - *Fix:* Set `boundingBoxes: []` across all scanner outputs (Zero Fabrication policy).

---

## 2. End-to-End Live Verification Matrix (4 Real Specimens)

All tests were executed against the live FastAPI endpoint `POST /api/detection/scan` with unconstrained categories (`category=""`, `crop_hint=""`).

| Parameter | Specimen 1 | Specimen 2 | Specimen 3 | Specimen 4 |
| :--- | :--- | :--- | :--- | :--- |
| **Image File** | `Bell_Pepper_Bacterial_Spot.jpg` | `4_Corn_Northern_Leaf_Blight.jpg` | `1_Apple_Scab.jpg` | `5_Tomato_Early_Blight.jpg` |
| **File Size** | 47,613 bytes | 14,488 bytes | 9,616 bytes | 18,261 bytes |
| **SHA-256 Hash** | `86585f03620be141958fc679fd6dc6393ab75f913c56946635a2c0b37db26aff` | `314ccd5ea9e83c1589f020ee1be6130bdf9a52b1f70a06250b0bcf79f2c22887` | `cc34c72a9d19c74ab2fe86204143856e370d0c981a90382535811b262bb15dda` | `9efbf33c1d9b350f44383c26cb7fb30836526ebef973305ae9f972b22ecf41d9` |
| **HTTP Status** | **200 OK** | **200 OK** | **200 OK** | **200 OK** |
| **Latency** | 272 ms | 194 ms | 198 ms | 185 ms |
| **Top-1 Crop** | Bell Pepper (Capsicum) | Corn (Maize) | Bell Pepper (Capsicum) | Tomato |
| **Top-1 Disease** | Bell Pepper - Bacterial Leaf Spot | Corn - Gray Leaf Spot | Bell Pepper - Healthy Specimen | Tomato - Mosaic Virus (ToMV) |
| **Top-1 Prob** | **61.40%** | **72.22%** | **64.11%** | **32.75%** |
| **Top-2 Candidate** | Healthy Bell Pepper (13.85%) | Tomato Mosaic Virus (16.02%) | Pepper Bacterial Spot (17.29%) | Healthy Bell Pepper (18.14%) |
| **Top-3 Candidate** | Tomato TYLCV (7.83%) | Corn Northern Blight (5.13%) | Healthy Blueberry (5.11%) | Pepper Bacterial Spot (13.67%) |
| **Uncertain Flag** | `False` (Top prob > 50%) | `False` (Top prob > 50%) | `False` (Top prob > 50%) | `True` (Top prob 32.75% < 50%) |
| **Bounding Boxes**| `[]` (Empty) | `[]` (Empty) | `[]` (Empty) | `[]` (Empty) |

---

## 3. Negative & Boundary Validation

| Test Case | Request Payload | Expected Behavior | Actual Behavior | Result |
| :--- | :--- | :--- | :--- | :--- |
| **Missing Image File** | `POST /api/detection/scan` (no file) | HTTP 400 Bad Request | `400 {"detail": "No image file provided for scanning."}` | **PASS** |
| **Empty File (0 bytes)**| `POST /api/detection/scan` (0-byte file) | HTTP 400 Bad Request | `400 {"detail": "Uploaded image file is empty."}` | **PASS** |
| **Sample Scans Isolation**| `GET /api/detection/sample-scans` | Curated sample benchmark list | Returns 8 benchmark library records, strictly separated from live scanner | **PASS** |
| **Zero Fabrication** | All scans | `boundingBoxes: []` | 0 fabricated boxes across all outputs | **PASS** |
| **Unit Test Suite** | `python -m unittest backend/tests/test_api.py` | 9/9 Tests Pass | `Ran 9 tests in 17.985s. OK` | **PASS** |
| **Frontend Production Build** | `npm --prefix frontend run build` | 0 errors | `vite build` completed in 14.59s with 0 errors | **PASS** |

---

## 4. Architectural Verification & Conclusion

1. **Deterministic Inference:** Every scanned image undergoes pure ONNX runtime inference through `plant_disease_mobilenet_v2.onnx` on CPU with true Softmax normalization.
2. **Dynamic Top-3 Differential Diagnoses:** The UI now renders a dedicated differential probability breakdown showing the top 3 neural candidates with confidence bars.
3. **No Silent Fallbacks:** If the neural inference engine is unavailable or an invalid file is passed, an explicit error state is rendered with retry actions. Tomato Early Blight is never substituted.
4. **Frozen Academic Baseline:** The academic baseline `leaf-b7-v1` remains securely frozen in `reports/plantvillage_baseline_v1.json` (94.18% Acc / 94.17% F1).
