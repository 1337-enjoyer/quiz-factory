"""Quiz Factory — FastAPI-приложение.

Роуты каталога викторин с адаптацией под уровень пользователя.
Запуск: ``uvicorn main:app --reload`` из папки backend/.
"""

import os
from contextlib import asynccontextmanager

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

import ai_service
import models

load_dotenv()

CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")
ADMIN_MODE = os.getenv("ADMIN_MODE", "false").strip().lower() == "true"
USER_ID = models.DEFAULT_USER_ID

# Порядок сложностей для сортировки каталога (от лёгких к сложным).
DIFFICULTY_ORDER = {"easy": 0, "medium": 1, "hard": 2}

# Режимы сортировки каталога викторин.
SORT_EASY_TO_HARD = "easy_to_hard"
SORT_HARD_TO_EASY = "hard_to_easy"
SORT_LEVEL_FIRST = "level_first"
SORT_OPTIONS = {SORT_EASY_TO_HARD, SORT_HARD_TO_EASY, SORT_LEVEL_FIRST}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Создаёт БД при старте приложения."""
    models.init_db()
    yield


app = FastAPI(title="Quiz Factory API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[CORS_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Схемы запросов ----------------------------------------------------------

class AnswerItem(BaseModel):
    """Один ответ пользователя."""

    question_id: int
    selected: int


class SubmitRequest(BaseModel):
    """Тело запроса на прохождение викторины."""

    answers: list[AnswerItem] = Field(default_factory=list)


class GenerateRequest(BaseModel):
    """Тело запроса на генерацию викторины (админ)."""

    topic: str
    difficulty: str = "medium"
    count: int = 5
    title: str | None = None


# --- Адаптация ---------------------------------------------------------------

def _adaptation_reason(rate: float) -> str:
    """Причина изменения уровня для журнала."""
    return f"correct_rate={round(rate * 100)}%"


def _compute_new_level(old_level: int, rate: float) -> int:
    """Правила изменения уровня по доле правильных ответов."""
    if rate > 0.8:
        return min(models.MAX_LEVEL, old_level + 1)
    if rate < 0.5:
        return max(models.MIN_LEVEL, old_level - 1)
    return old_level


# --- Служебные роуты ---------------------------------------------------------

@app.get("/api/health")
def health() -> dict:
    """Проверка доступности сервиса."""
    return {"status": "ok", "admin_mode": ADMIN_MODE}


# --- Викторины ---------------------------------------------------------------

@app.get("/api/quizzes")
def list_quizzes(
    limit: int | None = None,
    offset: int = 0,
    sort: str = SORT_EASY_TO_HARD,
) -> list[dict]:
    """Список викторин с выбором порядка сортировки.

    Режимы ``sort``:

    - ``easy_to_hard`` (по умолчанию) — от лёгких к сложным;
    - ``hard_to_easy`` — от сложных к лёгким;
    - ``level_first`` — сначала викторины, равные уровню пользователя
      (``recommended=true``).

    Независимо от режима поле ``recommended`` показывает, подходит ли
    викторина под текущий уровень. Внутри группы сверху оказываются
    самые популярные (по числу прохождений ``plays``), затем свежие.

    ``limit`` и ``offset`` обеспечивают постраничную выдачу для
    бесконечной прокрутки: фронтенд запрашивает по 20 штук.
    """
    if sort not in SORT_OPTIONS:
        sort = SORT_EASY_TO_HARD

    level = models.get_level(USER_ID)
    target = models.level_to_difficulty(level)

    quizzes = models.get_quizzes()
    for quiz in quizzes:
        quiz["recommended"] = quiz["difficulty"] == target

    # Сначала популярные и свежие (вторичный ключ), затем стабильная
    # сортировка по основному критерию выбранного режима.
    quizzes.sort(key=lambda q: (q["plays"], q["created_at"]), reverse=True)
    if sort == SORT_HARD_TO_EASY:
        quizzes.sort(
            key=lambda q: DIFFICULTY_ORDER.get(q["difficulty"], 1),
            reverse=True,
        )
    elif sort == SORT_LEVEL_FIRST:
        quizzes.sort(key=lambda q: q["recommended"], reverse=True)
    else:  # SORT_EASY_TO_HARD
        quizzes.sort(key=lambda q: DIFFICULTY_ORDER.get(q["difficulty"], 1))

    if offset > 0:
        quizzes = quizzes[offset:]
    if limit is not None:
        quizzes = quizzes[:limit]

    return [
        {
            "id": quiz["id"],
            "topic": quiz["topic"],
            "difficulty": quiz["difficulty"],
            "title": quiz["title"],
            "recommended": quiz["recommended"],
            "question_count": quiz["question_count"],
            "plays": quiz["plays"],
            "created_at": quiz["created_at"],
        }
        for quiz in quizzes
    ]


@app.get("/api/quizzes/{quiz_id}")
def get_quiz(quiz_id: int) -> dict:
    """Викторина с вопросами без правильных ответов."""
    quiz = models.get_quiz(quiz_id)
    if quiz is None:
        raise HTTPException(status_code=404, detail="Викторина не найдена")

    questions = models.get_questions(quiz_id, include_answers=False)
    return {
        "id": quiz["id"],
        "topic": quiz["topic"],
        "difficulty": quiz["difficulty"],
        "title": quiz["title"],
        "created_at": quiz["created_at"],
        "questions": questions,
    }


@app.post("/api/quizzes/{quiz_id}/submit")
def submit_quiz(quiz_id: int, payload: SubmitRequest) -> dict:
    """Проверка ответов, сохранение результата и адаптация уровня."""
    quiz = models.get_quiz(quiz_id)
    if quiz is None:
        raise HTTPException(status_code=404, detail="Викторина не найдена")

    questions = models.get_questions(quiz_id, include_answers=True)
    if not questions:
        raise HTTPException(
            status_code=400, detail="В викторине нет вопросов"
        )

    answers_map = {item.question_id: item.selected for item in payload.answers}

    total = len(questions)
    correct = 0
    review: list[dict] = []
    for question in questions:
        selected = answers_map.get(question["id"])
        selected_index = int(selected) if selected is not None else -1
        is_correct = selected_index == question["correct"]
        if is_correct:
            correct += 1
        review.append(
            {
                "question_id": question["id"],
                "question": question["question"],
                "options": question["options"],
                "correct": question["correct"],
                "selected": selected_index,
                "is_correct": is_correct,
                "explanation": question.get("explanation") or "",
            }
        )

    percent = round(correct / total * 100, 1)
    rate = correct / total

    old_level = models.get_level(USER_ID)
    new_level = _compute_new_level(old_level, rate)
    reason = _adaptation_reason(rate)

    if new_level != old_level:
        models.log_adaptation(
            USER_ID, quiz_id, old_level, new_level, reason
        )
        models.set_level(USER_ID, new_level)
        direction = "повышен" if new_level > old_level else "понижен"
        changes = f"Уровень {direction}: {old_level} → {new_level}"
    else:
        changes = f"Уровень не изменился: {old_level}"

    models.save_result(quiz_id, USER_ID, total, correct)

    return {
        "quiz_id": quiz_id,
        "total": total,
        "correct": correct,
        "percent": percent,
        "correct_rate": round(rate, 2),
        "old_level": old_level,
        "new_level": new_level,
        "changes": changes,
        "review": review,
    }


# --- Уровень и сброс ---------------------------------------------------------

@app.get("/api/level")
def get_level() -> dict:
    """Текущий уровень пользователя и последние 5 записей журнала."""
    level = models.get_level(USER_ID)
    return {
        "user_id": USER_ID,
        "level": level,
        "difficulty": models.level_to_difficulty(level),
        "log": models.get_adaptation_log(USER_ID, 5),
    }


@app.post("/api/reset")
def reset() -> dict:
    """Сброс уровня к 3 и очистка журнала адаптации."""
    level = models.reset(USER_ID)
    return {"level": level, "message": "Уровень сброшен к 3"}


# --- Админ: генерация --------------------------------------------------------

@app.post("/api/admin/generate")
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
    )

    return {
        "id": quiz_id,
        "topic": result["topic"],
        "difficulty": result["difficulty"],
        "title": result["title"],
        "count": len(questions),
        "source": result["source"],
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
