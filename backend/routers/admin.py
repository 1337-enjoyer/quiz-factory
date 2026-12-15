"""Админский роут генерации викторин через AI."""

from fastapi import APIRouter, HTTPException

import ai_service
import models
from config import ADMIN_MODE
from schemas import GenerateRequest

router = APIRouter(tags=["admin"])


@router.post("/api/admin/generate")
def admin_generate(payload: GenerateRequest) -> dict:
    """Генерация викторины через AI (только при ADMIN_MODE=true)."""
    if not ADMIN_MODE:
        raise HTTPException(
            status_code=403, detail="ADMIN_MODE выключен"
        )

    result = ai_service.generate_quiz(
        topic=payload.topic,
        difficulty=payload.difficulty,
        count=payload.count,
        title=payload.title,
    )

    questions = result["questions"]
    if not questions:
        raise HTTPException(
            status_code=502, detail="Не удалось сгенерировать вопросы"
        )

    quiz_id = models.create_quiz(
        topic=result["topic"],
        difficulty=result["difficulty"],
        title=result["title"],
        questions=questions,
        weight=result.get("weight"),
    )

    return {
        "id": quiz_id,
        "topic": result["topic"],
        "difficulty": result["difficulty"],
        "title": result["title"],
        "weight": round(float(result.get("weight", models.DEFAULT_WEIGHT)), 2),
        "count": len(questions),
        "source": result["source"],
    }
