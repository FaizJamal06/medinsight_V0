from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.db.models import User
from app.core.auth import get_current_user, require_role
from app.schemas.report_schemas import Report, ReportWithParsedData
from app.services.report_service import get_report, get_patient_reports

router = APIRouter()


@router.get("/patient/{patient_id}", response_model=List[Report])
async def get_patient_reports_endpoint(
    patient_id: int,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Get all reports for a patient."""
    return get_patient_reports(db, patient_id, current_user.id, current_user.role)


@router.get("/patient/{patient_id}/full", response_model=List[ReportWithParsedData])
async def get_patient_reports_with_data_endpoint(
    patient_id: int,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Get all reports for a patient with parsed data."""
    from app.services.report_service import get_patient_reports_with_data
    return get_patient_reports_with_data(db, patient_id, current_user.id, current_user.role)


@router.get("/{report_id}", response_model=Report)
async def get_report_endpoint(
    report_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a report by ID."""
    return get_report(db, report_id, current_user.id, current_user.role)


@router.get("/{report_id}/full", response_model=ReportWithParsedData)
async def get_report_with_data_endpoint(
    report_id: int,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Get a report with parsed data."""
    report = get_report(db, report_id, current_user.id, current_user.role)
    return report

