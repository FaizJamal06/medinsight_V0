from sqlalchemy.orm import Session
from app.db.models import Patient
from app.schemas.patient_schemas import PatientCreate, PatientUpdate
from fastapi import HTTPException, status


def create_patient(db: Session, patient: PatientCreate, doctor_id: int) -> Patient:
    """Create a new patient."""
    # Check if patient_id already exists
    existing = db.query(Patient).filter(Patient.patient_id == patient.patient_id).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Patient with this ID already exists"
        )
    
    db_patient = Patient(
        doctor_id=doctor_id,
        patient_id=patient.patient_id,
        first_name=patient.first_name,
        last_name=patient.last_name,
        date_of_birth=patient.date_of_birth
    )
    
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    
    return db_patient


def get_patient(db: Session, patient_id: int, doctor_id: int) -> Patient:
    """Get a patient by ID (only if belongs to doctor)."""
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    if patient.doctor_id != doctor_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this patient"
        )
    
    return patient


def get_patients(db: Session, doctor_id: int, skip: int = 0, limit: int = 100) -> list[Patient]:
    """Get all patients for a doctor."""
    return db.query(Patient).filter(Patient.doctor_id == doctor_id).offset(skip).limit(limit).all()


def update_patient(db: Session, patient_id: int, patient_update: PatientUpdate, doctor_id: int) -> Patient:
    """Update a patient."""
    patient = get_patient(db, patient_id, doctor_id)
    
    if patient_update.first_name is not None:
        patient.first_name = patient_update.first_name
    if patient_update.last_name is not None:
        patient.last_name = patient_update.last_name
    if patient_update.date_of_birth is not None:
        patient.date_of_birth = patient_update.date_of_birth
    
    db.commit()
    db.refresh(patient)
    
    return patient

