from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status, BackgroundTasks, Form
from sqlalchemy.orm import Session
from app.db.session import get_db, SessionLocal
from app.db.models import User
from app.core.auth import require_role
from app.schemas.report_schemas import Report
from app.services.upload_service import upload_report
from app.services.parsing_service import parse_report

router = APIRouter()


def parse_report_background(report_id: int):
    """Background task to parse report with its own DB session."""
    db = SessionLocal()
    try:
        parse_report(db, report_id)
    finally:
        db.close()


@router.post("/", response_model=Report, status_code=status.HTTP_201_CREATED)
async def upload_file(
    background_tasks: BackgroundTasks,
    patient_id: int = Form(...),
    file: UploadFile = File(...),
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Upload a medical report file."""
    # Upload file
    report = await upload_report(db, file, patient_id, current_user.id)
    
    # Trigger parsing in background
    background_tasks.add_task(parse_report_background, report.id)
    
    return report

