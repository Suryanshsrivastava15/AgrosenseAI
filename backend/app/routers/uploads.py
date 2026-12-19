from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from ..models.schemas import UploadRecord, UploadDetailResponse, DatabaseStatsResponse
from ..database import get_all_uploads, get_upload_by_id, insert_upload, delete_upload_by_id, get_database_stats

router = APIRouter(prefix="/api/uploads", tags=["User Uploads History"])

@router.get("", response_model=List[Dict[str, Any]])
async def list_uploads():
    """Retrieve history of uploaded foliage specimens and scans."""
    return get_all_uploads()

@router.get("/stats/summary", response_model=DatabaseStatsResponse)
async def get_upload_statistics():
    """Retrieve scan statistics and crop pathology trends from SQLite."""
    return get_database_stats()

@router.get("/{upload_id}", response_model=UploadDetailResponse)
async def get_upload_detail(upload_id: str):
    """Retrieve full details of a specific scan including raw AI diagnostic payload."""
    record = get_upload_by_id(upload_id)
    if not record:
        raise HTTPException(status_code=404, detail=f"Upload record '{upload_id}' not found")
    return record

@router.post("", response_model=Dict[str, str])
async def create_upload(body: UploadRecord):
    """Save an image scan result to user history."""
    insert_upload(body.model_dump())
    return {"status": "success", "id": body.id}

@router.delete("/{upload_id}")
async def delete_upload(upload_id: str):
    """Delete an upload record from history and clean up local file if stored."""
    success = delete_upload_by_id(upload_id)
    if not success:
        raise HTTPException(status_code=404, detail="Upload record not found")
    return {"status": "deleted", "id": upload_id}
