import os
os.environ.setdefault("KERAS_BACKEND", "torch")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

# Load environment variables
_curr_dir = os.path.dirname(os.path.abspath(__file__))
_backend_root = os.path.dirname(_curr_dir)
load_dotenv(os.path.join(_backend_root, ".env"))
load_dotenv()

# Import Routers
from .routers.detection import router as detection_router
from .routers.chat import router as chat_router
from .routers.analytics import router as analytics_router
from .routers.catalog import router as catalog_router
from .routers.uploads import router as uploads_router
from .routers.auth import router as auth_router
from .routers.report import router as report_router

app = FastAPI(
    title="AgroSense AI Backend API",
    description="Precision Agricultural AI Engine: Foliar Pathology Classification, Agronomic RAG Advisor, Microclimate Telemetry & Outbreak Monitoring.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS for Vite React Frontend (Port 3000)
cors_origins_env = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000,http://localhost:5173,http://127.0.0.1:5173")
origins = [origin.strip() for origin in cors_origins_env.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins if origins else ["*"],
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1|0\.0\.0\.0)(:\d+)?",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount Static Uploads Folder
UPLOADS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "uploads")
os.makedirs(UPLOADS_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOADS_DIR), name="uploads")

# Mount Static Samples Folder
SAMPLES_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "sample_test_images")
if os.path.exists(SAMPLES_DIR):
    app.mount("/samples", StaticFiles(directory=SAMPLES_DIR), name="samples")

# Include API Routers
app.include_router(detection_router)
app.include_router(chat_router)
app.include_router(analytics_router)
app.include_router(catalog_router)
app.include_router(uploads_router)
app.include_router(auth_router)
app.include_router(report_router)

@app.get("/")
async def root():
    return {
        "service": "AgroSense AI Backend",
        "status": "online",
        "documentation": "/docs",
        "version": "1.0.0",
        "description": "Smart Agriculture AI & Precision Agronomy System"
    }

@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "AgroSense AI Backend",
        "environment": "development" if os.getenv("DEBUG", "True").lower() == "true" else "production",
        "endpoints": {
            "detection": "/api/detection/scan",
            "sampleScans": "/api/detection/sample-scans",
            "feedback": "/api/detection/feedback",
            "ragChat": "/api/chat/rag",
            "chatSuggestions": "/api/chat/suggestions",
            "analytics": "/api/analytics/dashboard",
            "sensors": "/api/analytics/sensors",
            "sprayAdvisory": "/api/analytics/spray-advisory",
            "catalogCrops": "/api/catalog/crops",
            "catalogDiseases": "/api/catalog/diseases",
            "catalogSearch": "/api/catalog/search",
            "uploads": "/api/uploads",
            "uploadStats": "/api/uploads/stats/summary",
            "auth": "/api/auth/me",
            "report": "/api/report/scan/{scan_id}",
            "docs": "/docs"
        }
    }
