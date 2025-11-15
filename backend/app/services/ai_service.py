from sqlalchemy.orm import Session
from app.db.models import Report, ParsedData, AIInsight, InsightType
from app.schemas.ai_schemas import BiomarkerExplanation
import uuid
from typing import List


def generate_insights(db: Session, report_id: int) -> List[AIInsight]:
    """Generate AI insights from parsed report data."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise ValueError("Report not found")
    
    parsed_data = db.query(ParsedData).filter(ParsedData.report_id == report_id).first()
    if not parsed_data:
        raise ValueError("Report not yet parsed")
    
    insights = []
    data = parsed_data.data
    
    # Generate insights based on extracted data
    # This is a simplified version - in production, use ML models
    
    # Check for abnormal values
    if isinstance(data, dict):
        for biomarker, values in data.items():
            if isinstance(values, list) and len(values) > 0:
                value_obj = values[0]
                if isinstance(value_obj, dict) and "value" in value_obj:
                    value = value_obj["value"]
                    
                    # Example: Check LDL cholesterol
                    if biomarker.lower() == "ldl" and isinstance(value, (int, float)):
                        if value > 160:
                            explanation_obj = BiomarkerExplanation(
                                biomarker="LDL",
                                value=value,
                                reason=f"Value of {value} mg/dL is above recommended threshold of 160 mg/dL, indicating increased cardiovascular risk."
                            )
                            insight = AIInsight(
                                report_id=report_id,
                                insight_id=str(uuid.uuid4()),
                                type=InsightType.RISK_FLAG,
                                summary=f"Elevated LDL cholesterol ({value} mg/dL) detected",
                                explanation=[explanation_obj.model_dump()],
                                confidence=85
                            )
                            insights.append(insight)
                    
                    # Example: Check glucose
                    elif biomarker.lower() == "glucose" and isinstance(value, (int, float)):
                        if value > 140:
                            explanation_obj = BiomarkerExplanation(
                                biomarker="Glucose",
                                value=value,
                                reason=f"Glucose level of {value} mg/dL exceeds normal fasting range (70-100 mg/dL)."
                            )
                            insight = AIInsight(
                                report_id=report_id,
                                insight_id=str(uuid.uuid4()),
                                type=InsightType.ANOMALY,
                                summary=f"Elevated glucose level ({value} mg/dL)",
                                explanation=[explanation_obj.model_dump()],
                                confidence=80
                            )
                            insights.append(insight)
        
        # Trend deviation example (if multiple reports exist)
        patient_reports = db.query(Report).filter(Report.patient_id == report.patient_id).all()
        if len(patient_reports) > 1:
            # Simplified trend analysis
            explanation_obj = BiomarkerExplanation(
                biomarker="Historical Data",
                value=len(patient_reports),
                reason=f"Found {len(patient_reports)} previous reports. Consider comparing values over time for trend analysis."
            )
            insight = AIInsight(
                report_id=report_id,
                insight_id=str(uuid.uuid4()),
                type=InsightType.TREND_DEVIATION,
                summary="Multiple reports available for trend analysis",
                explanation=[explanation_obj.model_dump()],
                confidence=70
            )
            insights.append(insight)
    
    # Save insights to database
    for insight in insights:
        db.add(insight)
    
    db.commit()
    
    for insight in insights:
        db.refresh(insight)
    
    return insights

