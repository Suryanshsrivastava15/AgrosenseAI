from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class BoundingBox(BaseModel):
    x: float = Field(0.0, description="X coordinate percentage (0-100)")
    y: float = Field(0.0, description="Y coordinate percentage (0-100)")
    w: float = Field(0.0, description="Width percentage (0-100)")
    h: float = Field(0.0, description="Height percentage (0-100)")
    label: str = Field("Lesion", description="Diagnostic label or lesion type")
    confidence: Optional[float] = Field(None, description="Confidence score for this specific lesion")

class Remedies(BaseModel):
    organic: List[str] = Field(default_factory=list)
    organicHi: List[str] = Field(default_factory=list)
    chemical: List[str] = Field(default_factory=list)
    chemicalHi: List[str] = Field(default_factory=list)
    prevention: List[str] = Field(default_factory=list)
    preventionHi: List[str] = Field(default_factory=list)
    irrigation: List[str] = Field(default_factory=list)
    irrigationHi: List[str] = Field(default_factory=list)


class DiagnosisResponse(BaseModel):
    id: str
    name: str
    nameHi: str
    crop: str
    cropHi: str
    category: str
    imageType: str = "leaf"
    diseaseName: str
    diseaseNameHi: str
    pathogen: str
    pathogenType: str
    pathogenTypeHi: str
    confidence: float
    severity: str  # "mild" | "moderate" | "severe"
    spreadRisk: str
    spreadRiskHi: str
    optimalConditions: str
    optimalConditionsHi: str
    imageUrl: str
    boundingBoxes: List[BoundingBox] = []
    remedies: Remedies
    timestamp: Optional[str] = None
    isHealthy: bool = False
    uncertain: bool = False
    modelVersion: str = "leaf-mobilenet-v1"
    processingTimeMs: int = 0
    qualityMetrics: Optional[Dict[str, Any]] = None
    topPredictions: List[Dict[str, Any]] = []
    qualityStatus: str = "passed"
    warningMessage: Optional[str] = None

class ScanFeedbackRequest(BaseModel):
    scan_id: str
    feedback: str  # "correct" | "wrong"
    corrected_crop: Optional[str] = None
    corrected_disease: Optional[str] = None
    verified: bool = False
    notes: Optional[str] = ""
    model_version: Optional[str] = "leaf-mobilenet-v1"

class ScanFeedbackResponse(BaseModel):
    status: str
    message: str
    scan_id: str

class RagChatRequest(BaseModel):
    query: str
    language: Optional[str] = "en"  # "en" or "hi"
    scan_context: Optional[Dict[str, Any]] = None

class RagChatResponse(BaseModel):
    id: int
    sender: str = "bot"
    text: str
    citations: List[str] = []
    suggested_actions: List[str] = []

class WeeklyDataPoint(BaseModel):
    day: str
    count: int
    height: str

class RegionalRisk(BaseModel):
    zone: str
    crop: str
    disease: str
    threatLevel: str
    affectedArea: str

class DashboardMetrics(BaseModel):
    totalScans: str
    accuracyRate: str
    activeOutbreaks: str
    healthyRatio: str
    weeklyData: List[WeeklyDataPoint]
    regionalRisks: List[RegionalRisk]

class SensorTelemetry(BaseModel):
    ambientTempC: float
    relativeHumidityPct: float
    soilMoisturePct: float
    leafWetnessHours: float
    pathogenSporeRisk: str
    recommendedIrrigation: str
    lastUpdated: str

class UserLoginRequest(BaseModel):
    email: str
    password: Optional[str] = ""

class UserRegisterRequest(BaseModel):
    name: str
    email: str
    password: Optional[str] = ""
    role: Optional[str] = "Agronomist"
    institution: Optional[str] = "AgroSense Global Research"

class UserProfile(BaseModel):
    name: str
    email: str
    role: str
    institution: str
    avatar: str
    isLoggedIn: bool

class UploadRecord(BaseModel):
    id: str
    name: str
    crop: str
    date: str
    status: str
    severity: str
    confidence: str
    image: str

class UploadDetailResponse(BaseModel):
    id: str
    name: str
    crop: str
    date: str
    status: str
    severity: str
    confidence: str
    image: str
    raw_data: Optional[Dict[str, Any]] = None
    created_at: Optional[str] = None

class SprayAdvisoryResponse(BaseModel):
    isSafeToSpray: bool
    windowStatus: str  # "Optimal" | "Marginal" | "Unsafe"
    advisoryText: str
    advisoryTextHi: str
    windSpeedKph: float
    rainProbabilityPct: float
    temperatureC: float
    relativeHumidityPct: float
    recommendedAdjuvant: str
    restrictedChemicals: List[str]

class CropItem(BaseModel):
    id: str
    name: str
    nameHi: str
    scientificName: str
    category: str
    family: str
    commonDiseases: List[str]
    optimalTemp: str
    soilPh: str
    image: str

class DiseaseItem(BaseModel):
    id: str
    name: str
    nameHi: str
    pathogen: str
    pathogenType: str
    susceptibleCrops: List[str]
    symptoms: str
    symptomsHi: str
    chemicalControl: Optional[str] = None
    organicControl: Optional[str] = None

class DatabaseStatsResponse(BaseModel):
    totalScans: int
    diseaseDetections: int
    healthyDetections: int
    topCrops: List[Dict[str, Any]]
    recentActivityCount: int

