from fastapi import APIRouter
from ..models.schemas import DashboardMetrics, SensorTelemetry, SprayAdvisoryResponse
from ..services.sensor_service import sensor_service

router = APIRouter(prefix="/api/analytics", tags=["Farm Analytics & Telemetry"])

@router.get("/dashboard", response_model=DashboardMetrics)
async def get_dashboard_summary():
    """Retrieve high-level farm diagnostic metrics and disease outbreak zones."""
    return sensor_service.get_dashboard_metrics()

@router.get("/sensors", response_model=SensorTelemetry)
async def get_realtime_sensors():
    """Retrieve micro-meteorological sensors, soil moisture, and leaf wetness threat indices."""
    return sensor_service.get_current_telemetry()

@router.get("/spray-advisory", response_model=SprayAdvisoryResponse)
async def get_spray_window_advisory():
    """
    Precision agriculture spray advisor.
    Determines if current microclimate (wind, temperature, precipitation chance, humidity)
    permits safe pesticide or fungicide application without drift or wash-off.
    """
    return sensor_service.get_spray_advisory()
