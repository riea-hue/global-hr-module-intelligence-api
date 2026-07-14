from fastapi import APIRouter, Depends

from app.api.dependencies import get_settings


router = APIRouter(tags=["System"])


@router.get("/health")
def health(settings=Depends(get_settings)):
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "version": settings.VERSION,
        "provider": settings.PROVIDER,
    }


@router.get("/version")
def version(settings=Depends(get_settings)):
    return {"version": settings.VERSION}
