from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import User
from app.core.auth import require_role
from app.schemas.report_schemas import ParsedData
from app.services.parsing_service import parse_report

router = APIRouter()


@router.post("/report/{report_id}", response_model=ParsedData)
async def parse_report_endpoint(
    report_id: int,
    current_user: User = Depends(require_role("doctor", "nurse")),
    db: Session = Depends(get_db)
):
    """Manually trigger parsing for a report."""
    try:
        return parse_report(db, report_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

