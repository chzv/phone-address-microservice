from fastapi import APIRouter

from app.api.v1.endpoints.phones import router as phones_router

router = APIRouter()
router.include_router(phones_router, prefix="/phones", tags=["phones"])
