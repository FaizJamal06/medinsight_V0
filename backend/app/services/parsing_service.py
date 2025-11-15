from sqlalchemy.orm import Session
from pathlib import Path
from app.db.models import Report, ParsedData
from app.core.security import decrypt_data
from app.utils.pdf_utils import extract_text_from_pdf, parse_lab_values
from app.utils.hl7_utils import parse_hl7
import json


def parse_report(db: Session, report_id: int) -> ParsedData:
    """Parse a medical report and extract structured data."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise ValueError("Report not found")
    
    # Read and decrypt file
    with open(report.file_path, "rb") as f:
        encrypted_content = f.read()
    
    file_content = decrypt_data(encrypted_content)
    
    # Parse based on file type
    parsed_data = {}
    extraction_metadata = {
        "file_type": report.mime_type,
        "parser_version": "1.0"
    }
    
    if report.mime_type == "application/pdf":
        text = extract_text_from_pdf(file_content)
        parsed_data = parse_lab_values(text)
        extraction_metadata["text_length"] = len(text)
        extraction_metadata["extraction_method"] = "pdf_text_extraction"
    
    elif report.mime_type == "text/plain" and Path(report.file_name).suffix.lower() == ".hl7":
        text = file_content.decode("utf-8", errors="ignore")
        parsed_data = parse_hl7(text)
        extraction_metadata["extraction_method"] = "hl7_parser"
    
    elif report.mime_type == "text/plain":
        text = file_content.decode("utf-8", errors="ignore")
        parsed_data = parse_lab_values(text)
        extraction_metadata["extraction_method"] = "text_parsing"
    
    elif report.mime_type == "application/json":
        parsed_data = json.loads(file_content.decode("utf-8"))
        extraction_metadata["extraction_method"] = "json_parse"
    
    else:
        # Fallback: try to extract text
        try:
            text = file_content.decode("utf-8", errors="ignore")
            parsed_data = parse_lab_values(text)
            extraction_metadata["extraction_method"] = "fallback_text"
        except:
            parsed_data = {"raw_content": "Unable to parse file"}
            extraction_metadata["extraction_method"] = "unparseable"
    
    # Calculate confidence score (simplified)
    confidence_score = 85 if parsed_data else 30
    
    # Create or update parsed data
    existing = db.query(ParsedData).filter(ParsedData.report_id == report_id).first()
    if existing:
        existing.data = parsed_data
        existing.confidence_score = confidence_score
        existing.extraction_metadata = extraction_metadata
        db.commit()
        db.refresh(existing)
        return existing
    else:
        db_parsed = ParsedData(
            report_id=report_id,
            data=parsed_data,
            confidence_score=confidence_score,
            extraction_metadata=extraction_metadata
        )
        db.add(db_parsed)
        db.commit()
        db.refresh(db_parsed)
        return db_parsed

