import os
import sys

os.environ.setdefault("KERAS_BACKEND", "torch")

import uvicorn
from dotenv import load_dotenv

# Ensure backend folder is in Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Configure UTF-8 encoding for Windows terminals
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
_backend_dir = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(_backend_dir, ".env"))
load_dotenv()

if __name__ == "__main__":
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8000"))
    reload = os.getenv("DEBUG", "True").lower() == "true"

    print("=" * 65)
    print("  🌾 AgroSense AI Precision Agriculture Backend Server")
    print(f"  🚀 Server running on: http://{host}:{port}")
    print(f"  📖 Interactive Swagger Docs: http://{host}:{port}/docs")
    print(f"  🌿 Health Check: http://{host}:{port}/api/health")
    print("=" * 65)

    uvicorn.run("app.main:app", host=host, port=port, reload=reload)
