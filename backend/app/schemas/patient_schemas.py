from pydantic import BaseModel
from datetime import datetime
from app.schemas.base_schemas import BaseSchema


class PatientBase(BaseModel):
    patient_id: str
    first_name: str
    last_name: str
    date_of_birth: datetime | None = None


class PatientCreate(PatientBase):
    pass


class PatientUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    date_of_birth: datetime | None = None


class Patient(PatientBase, BaseSchema):
    id: int
    doctor_id: int
    created_at: datetime
    updated_at: datetime | None

