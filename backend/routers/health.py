"""Служебный роут проверки доступности сервиса."""

from fastapi import APIRouter

from config import ADMIN_MODE

router = APIRouter(tags=["service"])


@router.get("/api/health")
def health() -> dict:
    """Проверка доступности сервиса."""
    return {"status": "ok", "admin_mode": ADMIN_MODE}
