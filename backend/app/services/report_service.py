from sqlalchemy.orm import Session
from app.db.models import Report, Patient, ParsedData
from fastapi import HTTPException, status
from typing import List
from app.schemas.report_schemas import ReportWithParsedData


def get_report(db: Session, report_id: int, user_id: int, user_role: str) -> Report:
    """Get a report by ID with authorization check."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    
    # Check authorization
    if user_role == "doctor":
        if report.patient.doctor_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this report"
            )
    elif user_role == "admin":
        # Admins cannot access PHI
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admins cannot access patient reports"
        )
    
    return report


def get_patient_reports(db: Session, patient_id: int, user_id: int, user_role: str) -> List[Report]:
    """Get all reports for a patient."""
    # Verify patient access
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    if user_role == "doctor" and patient.doctor_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this patient's reports"
        )
    
    return db.query(Report).filter(Report.patient_id == patient_id).order_by(Report.created_at.desc()).all()


def get_patient_reports_with_data(db: Session, patient_id: int, user_id: int, user_role: str) -> List[ReportWithParsedData]:
    """Get all reports for a patient with parsed data."""
    # Verify patient access
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    if user_role == "doctor" and patient.doctor_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this patient's reports"
        )
    
    # Use joinedload to eagerly load parsed_data
    from sqlalchemy.orm import joinedload
    reports = db.query(Report).options(joinedload(Report.parsed_data)).filter(
        Report.patient_id == patient_id
    ).order_by(Report.created_at.asc()).all()
    
    # Convert to ReportWithParsedData schema
    result = []
    for report in reports:
      # Access parsed_data through relationship
      parsed_data_obj = report.parsed_data
      
      # Convert to Pydantic model if parsed_data exists
      from app.schemas.report_schemas import ParsedData as ParsedDataSchema
      parsed_data_schema = None
      if parsed_data_obj:
        parsed_data_schema = ParsedDataSchema(
          id=parsed_data_obj.id,
          report_id=parsed_data_obj.report_id,
          data=parsed_data_obj.data,
          confidence_score=parsed_data_obj.confidence_score,
          extraction_metadata=parsed_data_obj.extraction_metadata,
          created_at=parsed_data_obj.created_at,
          updated_at=parsed_data_obj.updated_at
        )
      
      result.append(ReportWithParsedData(
        id=report.id,
        patient_id=report.patient_id,
        uploader_id=report.uploader_id,
        file_name=report.file_name,
        file_path=report.file_path,
        file_size=report.file_size,
        mime_type=report.mime_type,
        file_hash=report.file_hash,
        version=report.version,
        parent_report_id=report.parent_report_id,
        created_at=report.created_at,
        parsed_data=parsed_data_schema
      ))
    
    return result

