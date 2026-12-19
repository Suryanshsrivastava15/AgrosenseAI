# 🌾 AgroSense AI - Backend Service

High-performance Python FastAPI backend powering the AgroSense AI Precision Agriculture platform. Grounded in ICAR/FAO agronomic guidelines, foliar computer vision pathology datasets, and microclimate telemetry.

---

## 🚀 Quick Start

### 1. Install Dependencies
Make sure you have Python 3.10+ installed. Open terminal in the `backend` folder and run:

```bash
pip install -r requirements.txt
```

### 2. Configure Environment (Optional)
A default `.env` file is included. You can adjust ports or add a Gemini API key if desired:
```env
PORT=8000
HOST=127.0.0.1
DEBUG=True
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
GEMINI_API_KEY=
```

### 3. Start the Server
Run the startup script:
```bash
python run.py
```
Or directly with Uvicorn:
```bash
uvicorn app.main:app --reload --port 8000
```

---

## 📖 API Documentation

Once the server is running, visit:
- **Interactive Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc UI**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
- **Health Check**: [http://127.0.0.1:8000/api/health](http://127.0.0.1:8000/api/health)

---

## 📡 Complete API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/detection/scan` | Analyze uploaded crop image for diseases and bounding boxes (saves image to `/uploads/` and persists to SQLite) |
| `GET` | `/api/detection/sample-scans` | Curated benchmark scans (Tomato, Apple, Potato, Corn) |
| `POST` | `/api/detection/feedback` | Record farmer diagnostic feedback (`correct` / `wrong`) |
| `POST` | `/api/chat/rag` | Query Agricultural RAG Advisor (Hindi & English, with Gemini API / ICAR grounding) |
| `GET` | `/api/chat/suggestions` | Suggested agronomic questions in English or Hindi |
| `GET` | `/api/analytics/dashboard` | Regional outbreak zones & dynamic scan activity stats |
| `GET` | `/api/analytics/sensors` | Real-time microclimate, humidity & soil moisture risk index |
| `GET` | `/api/analytics/spray-advisory` | Precision chemical spray window (wind, temp, rain probability safe threshold) |
| `GET` | `/api/catalog/crops` | Crops directory categorized by leaves, fruits, vegetables |
| `GET` | `/api/catalog/crops/{id}` | Botanical profile for a single crop |
| `GET` | `/api/catalog/diseases` | Comprehensive disease encyclopedia filtered by crop |
| `GET` | `/api/catalog/diseases/{id}` | Pathology profile for a single disease |
| `GET` | `/api/catalog/search?q=...` | Unified search across crops and diseases |
| `GET` | `/api/uploads` | User scan history (stored in SQLite) |
| `GET` | `/api/uploads/stats/summary` | Scan counts and disease breakdown |
| `GET` | `/api/uploads/{id}` | Specific scan record with raw AI diagnostic data |
| `POST` | `/api/uploads` | Save new scan entry |
| `DELETE` | `/api/uploads/{id}` | Delete scan entry and remove local image file from disk |
| `GET` | `/api/report/scan/{scan_id}` | Generate clinical diagnostic report data from SQLite scan |
| `POST` | `/api/auth/login` | Agronomist profile login |
| `POST` | `/api/auth/register` | Register new field researcher |
| `GET` | `/api/auth/me` | Current authenticated researcher |
| `GET` | `/uploads/{filename}` | Stored specimen images (static file mount) |

---

## 🗄️ Database & Storage
- **Database**: Built-in SQLite database at `backend/data/agrosense.db` which is automatically created and seeded on first launch.
- **Uploaded Specimen Images**: Automatically stored with unique UUIDs in `backend/data/uploads/` and served via `/uploads/...`.
