from fastapi import APIRouter
from app.api.v1.routes import auth, patients, reports, uploads, parsing, insights

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(patients.router, prefix="/patients", tags=["patients"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
api_router.include_router(uploads.router, prefix="/uploads", tags=["uploads"])
api_router.include_router(parsing.router, prefix="/parsing", tags=["parsing"])
api_router.include_router(insights.router, prefix="/insights", tags=["insights"])

