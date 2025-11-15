from pydantic import BaseModel
from datetime import datetime
from app.schemas.base_schemas import BaseSchema
from app.db.models import InsightType


class BiomarkerExplanation(BaseModel):
    biomarker: str
    value: float | str
    reason: str


class AIInsightBase(BaseModel):
    type: InsightType
    summary: str
    explanation: list[BiomarkerExplanation]
    confidence: int  # 0-100


class AIInsightCreate(AIInsightBase):
    report_id: int
    insight_id: str


class AIInsight(AIInsightBase, BaseSchema):
    id: int
    report_id: int
    insight_id: str
    created_at: datetime

