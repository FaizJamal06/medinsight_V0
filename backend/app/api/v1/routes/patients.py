from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.db.models import User
from app.core.auth import get_current_user, require_role
from app.schemas.patient_schemas import Patient, PatientCreate, PatientUpdate
from app.services.patient_service import (
    create_patient,
    get_patient,
    get_patients,
    update_patient
)

router = APIRouter()


@router.post("/", response_model=Patient, status_code=status.HTTP_201_CREATED)
async def create_patient_endpoint(
    patient: PatientCreate,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Create a new patient."""
    return create_patient(db, patient, current_user.id)


@router.get("/", response_model=List[Patient])
async def list_patients(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Get all patients for the current doctor."""
    return get_patients(db, current_user.id, skip, limit)


@router.get("/{patient_id}", response_model=Patient)
async def get_patient_endpoint(
    patient_id: int,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Get a patient by ID."""
    return get_patient(db, patient_id, current_user.id)


@router.put("/{patient_id}", response_model=Patient)
async def update_patient_endpoint(
    patient_id: int,
    patient_update: PatientUpdate,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Update a patient."""
    return update_patient(db, patient_id, patient_update, current_user.id)

