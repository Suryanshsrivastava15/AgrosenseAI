import os
import uuid
from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Request
from typing import Optional, List, Dict, Any
from ..models.schemas import DiagnosisResponse, ScanFeedbackRequest, ScanFeedbackResponse
from ..services.ai_classifier import ai_classifier
from ..database import save_feedback, insert_upload

router = APIRouter(prefix="/api/detection", tags=["Plant Disease Detection"])

UPLOADS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "uploads")
os.makedirs(UPLOADS_DIR, exist_ok=True)

@router.get("/sample-scans", response_model=List[Dict[str, Any]])
async def get_sample_scans():
    """Retrieve benchmark curated plant pathology scans."""
    return ai_classifier.get_sample_scans()

@router.post("/scan", response_model=DiagnosisResponse)
async def scan_foliage_image(
    request: Request,
    file: Optional[UploadFile] = File(None),
    crop_hint: Optional[str] = Form(""),
    category: Optional[str] = Form("")
):
    """
    Analyze uploaded plant foliage image with Real Neural Network Inference.
    Performs pre-flight image quality check, runs MobileNetV2 ONNX inference,
    calculates genuine Softmax probabilities and uncertainty, and persists record to SQLite.
    Never returns static, mock, or hardcoded diagnoses.
    """
    if not file:
        raise HTTPException(status_code=400, detail="No image file provided for scanning.")

    filename = file.filename or "uploaded_leaf.jpg"
    content_type = file.content_type or "image/jpeg"
    file_bytes = await file.read()

    if not file_bytes or len(file_bytes) == 0:
        raise HTTPException(status_code=400, detail="Uploaded image file is empty.")

    # Save uploaded image to disk
    unique_filename = f"{uuid.uuid4().hex[:8]}_{filename.replace(' ', '_')}"
    local_path = os.path.join(UPLOADS_DIR, unique_filename)
    saved_image_url = f"/uploads/{unique_filename}"
    try:
        with open(local_path, "wb") as f:
            f.write(file_bytes)
    except Exception as e:
        print(f"[AgroSense] Warning: Could not save image to disk: {e}")

    # Run AI Pathology Classifier
    diagnosis = ai_classifier.analyze_image(
        file_bytes=file_bytes,
        filename=filename,
        content_type=content_type,
        crop_hint=crop_hint or "",
        category=category or "",
        image_url=saved_image_url
    )

    if diagnosis.qualityStatus == "error":
        raise HTTPException(status_code=503, detail=diagnosis.warningMessage or "AI model inference is currently unavailable.")

    # Persist scan into database history
    insert_upload({
        "id": diagnosis.id,
        "name": filename,
        "crop": diagnosis.crop,
        "status": f"{diagnosis.diseaseName}",
        "severity": diagnosis.severity.capitalize(),
        "confidence": f"{round(diagnosis.confidence, 1)}%",
        "image": diagnosis.imageUrl,
        "raw_data": diagnosis.model_dump()
    })

    return diagnosis

@router.post("/feedback", response_model=ScanFeedbackResponse)
async def submit_diagnostic_feedback(body: ScanFeedbackRequest):
    """
    Allow farmers and plant pathologists to submit accuracy feedback ('correct' | 'wrong').
    Feedback is stored with verification flags for active model refinement.
    """
    if body.feedback not in ["correct", "wrong"]:
        raise HTTPException(status_code=400, detail="Feedback must be either 'correct' or 'wrong'")

    save_feedback(
        scan_id=body.scan_id,
        feedback=body.feedback,
        corrected_crop=body.corrected_crop,
        corrected_disease=body.corrected_disease,
        verified=body.verified,
        model_version=body.model_version or "leaf-mobilenet-v1",
        notes=body.notes or ""
    )

    return ScanFeedbackResponse(
        status="success",
        message="Feedback logged successfully for active model refinement.",
        scan_id=body.scan_id
    )

@router.get("/feedback", response_model=List[Dict[str, Any]])
async def list_feedback_logs():
    """Retrieve logged feedback and pathologist corrections."""
    from ..database import get_all_feedback
    return get_all_feedback()

@router.get("/models", response_model=List[Dict[str, Any]])
async def list_registered_models():
    """Retrieve certified model versions, architecture specifications, and test accuracy."""
    from ..database import get_model_registry
    return get_model_registry()
