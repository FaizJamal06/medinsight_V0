from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.db.models import User, AIInsight
from app.core.auth import require_role
from app.schemas.ai_schemas import AIInsight as AIInsightSchema
from app.services.ai_service import generate_insights

router = APIRouter()


@router.post("/report/{report_id}/generate", response_model=List[AIInsightSchema])
async def generate_insights_endpoint(
    report_id: int,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Generate AI insights for a report."""
    try:
        insights = generate_insights(db, report_id)
        return insights
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.get("/report/{report_id}", response_model=List[AIInsightSchema])
async def get_insights_endpoint(
    report_id: int,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Get all AI insights for a report."""
    insights = db.query(AIInsight).filter(AIInsight.report_id == report_id).all()
    return insights

