from fastapi import FastAPI
from backend.app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    debug=settings.DEBUG,
    description=(
        "An AI-powered platform for business KPI prediction, "
        "operational anomaly detection, forecasting, and recommendations."
    ),
)


@app.get("/", tags=["Health"])
async def root():
    return {
        "message": "Predictive AI and Anomaly Detection System is running!",
        "version": settings.PROJECT_VERSION,
        "status": "healthy",
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "application": settings.PROJECT_NAME,
    }
