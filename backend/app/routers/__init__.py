from .detection import router as detection_router
from .chat import router as chat_router
from .analytics import router as analytics_router
from .catalog import router as catalog_router
from .uploads import router as uploads_router
from .auth import router as auth_router
from .report import router as report_router

__all__ = [
    "detection_router",
    "chat_router",
    "analytics_router",
    "catalog_router",
    "uploads_router",
    "auth_router",
    "report_router"
]
