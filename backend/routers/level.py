"""Роуты уровня пользователя и сброса адаптации."""

from fastapi import APIRouter

import models
from config import USER_ID

router = APIRouter(tags=["level"])


@router.get("/api/level")
def get_level() -> dict:
    """Текущий уровень пользователя и последние 5 записей журнала."""
    level = models.get_level(USER_ID)
    return {
        "user_id": USER_ID,
        "level": level,
        "difficulty": models.level_to_difficulty(level),
        "log": models.get_adaptation_log(USER_ID, 5),
    }


@router.post("/api/reset")
def reset() -> dict:
    """Сброс уровня к 3 и очистка журнала адаптации."""
    level = models.reset(USER_ID)
    return {"level": level, "message": "Уровень сброшен к 3"}
