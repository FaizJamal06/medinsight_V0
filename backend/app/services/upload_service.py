from sqlalchemy.orm import Session
from fastapi import UploadFile, HTTPException, status
from app.db.models import Report, Patient
from app.utils.file_utils import (
    validate_file_extension,
    validate_file_size,
    save_encrypted_file,
    get_mime_type
)
from app.schemas.report_schemas import ReportCreate


async def upload_report(
    db: Session,
    file: UploadFile,
    patient_id: int,
    uploader_id: int
) -> Report:
    """Upload and store a medical report."""
    # Validate file
    if not validate_file_extension(file.filename):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Allowed: {', '.join(['.pdf', '.txt', '.hl7', '.docx', '.json', '.xml'])}"
        )
    
    # Read file content
    file_content = await file.read()
    
    if not validate_file_size(len(file_content)):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large. Max size: 30MB"
        )
    
    # Verify patient exists and belongs to uploader
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    if patient.doctor_id != uploader_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to upload reports for this patient"
        )
    
    # Save encrypted file
    file_path, file_hash = save_encrypted_file(file_content, file.filename)
    mime_type = get_mime_type(file.filename)
    
    # Create report record
    db_report = Report(
        patient_id=patient_id,
        uploader_id=uploader_id,
        file_name=file.filename,
        file_path=file_path,
        file_size=len(file_content),
        mime_type=mime_type,
        file_hash=file_hash,
        version=1
    )
    
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    
    return db_report

