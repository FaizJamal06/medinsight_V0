from pydantic import BaseModel
from datetime import datetime
from app.schemas.base_schemas import BaseSchema


class ReportBase(BaseModel):
    file_name: str
    file_size: int
    mime_type: str


class ReportCreate(ReportBase):
    patient_id: int


class Report(ReportBase, BaseSchema):
    id: int
    patient_id: int
    uploader_id: int
    file_path: str
    file_hash: str
    version: int
    parent_report_id: int | None = None
    created_at: datetime


class ParsedDataBase(BaseModel):
    data: dict
    confidence_score: int | None = None
    extraction_metadata: dict | None = None


class ParsedData(ParsedDataBase, BaseSchema):
    id: int
    report_id: int
    created_at: datetime
    updated_at: datetime | None


class ReportWithParsedData(Report):
    parsed_data: ParsedData | None = None

