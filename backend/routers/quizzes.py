"""Роуты каталога викторин: список, получение и прохождение."""

from fastapi import APIRouter, HTTPException

import models
from config import USER_ID
from schemas import SubmitRequest

router = APIRouter(tags=["quizzes"])

# Допуск: насколько вес викторины может отличаться от веса пользователя,
# чтобы викторина считалась рекомендованной.
RECOMMEND_TOLERANCE = 1.0

# Режимы сортировки каталога викторин.
SORT_EASY_TO_HARD = "easy_to_hard"
SORT_HARD_TO_EASY = "hard_to_easy"
SORT_LEVEL_FIRST = "level_first"
SORT_OPTIONS = {SORT_EASY_TO_HARD, SORT_HARD_TO_EASY, SORT_LEVEL_FIRST}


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


def _compute_new_weight(old_weight: float, rate: float) -> float:
    """Калибровка веса сложности викторины по результату прохождения.

    Вес отражает фактическую сложность викторины и обновляется глобально
    (для всех пользователей) по принципу «как показал себя результат»:

    - много правильных ответов (rate > 0.8) — викторина оказалась проще,
      чем считалось, вес уменьшается;
    - мало правильных ответов (rate < 0.5) — викторина сложнее, вес
      увеличивается;
    - иначе вес не меняется.

    Так вес сходится к реальной сложности: пройденный без ошибок «сложный»
    тест опускается по весам, а заваленный «лёгкий» — поднимается.
    """
    if rate > 0.8:
        return models.clamp_weight(old_weight - models.WEIGHT_STEP)
    if rate < 0.5:
        return models.clamp_weight(old_weight + models.WEIGHT_STEP)
    return old_weight


@router.get("/api/quizzes")
def list_quizzes(
    limit: int | None = None,
    offset: int = 0,
    sort: str = SORT_EASY_TO_HARD,
) -> list[dict]:
    """Список викторин с выбором порядка сортировки по весам сложности.

    Каждый элемент каталога содержит числовой ``weight`` — вес сложности
    викторины, который динамически меняется после прохождений.

    Режимы ``sort``:

    - ``easy_to_hard`` (по умолчанию) — по возрастанию веса;
    - ``hard_to_easy`` — по убыванию веса;
    - ``level_first`` — сначала викторины, близкие к уровню пользователя
      (``recommended=true``), затем по близости веса к уровню.

    Пользователь считается «на уровне веса L» (L = его уровень 1..5).
    Поле ``recommended`` = ``true``, если вес викторины отличается от
    уровня пользователя не более чем на ``RECOMMEND_TOLERANCE``.

    Внутри группы сверху оказываются самые популярные (по числу
    прохождений ``plays``), затем свежие.

    ``limit`` и ``offset`` обеспечивают постраничную выдачу для
    бесконечной прокрутки: фронтенд запрашивает по 20 штук.
    """
    if sort not in SORT_OPTIONS:
        sort = SORT_EASY_TO_HARD

    level = models.get_level(USER_ID)
    target_weight = float(level)

    quizzes = models.get_quizzes()
    for quiz in quizzes:
        quiz["recommended"] = (
            abs(float(quiz["weight"]) - target_weight) <= RECOMMEND_TOLERANCE
        )

    # Сначала популярные и свежие (вторичный ключ), затем стабильная
    # сортировка по основному критерию выбранного режима (по весам).
    quizzes.sort(key=lambda q: (q["plays"], q["created_at"]), reverse=True)
    if sort == SORT_HARD_TO_EASY:
        quizzes.sort(key=lambda q: float(q["weight"]), reverse=True)
    elif sort == SORT_LEVEL_FIRST:
        quizzes.sort(
            key=lambda q: (
                q["recommended"],
                -abs(float(q["weight"]) - target_weight),
            ),
            reverse=True,
        )
    else:  # SORT_EASY_TO_HARD
        quizzes.sort(key=lambda q: float(q["weight"]))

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
            "weight": round(float(quiz["weight"]), 2),
            "recommended": quiz["recommended"],
            "question_count": quiz["question_count"],
            "plays": quiz["plays"],
            "created_at": quiz["created_at"],
        }
        for quiz in quizzes
    ]


@router.get("/api/quizzes/{quiz_id}")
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
        "weight": round(float(quiz["weight"]), 2),
        "created_at": quiz["created_at"],
        "questions": questions,
        "weight_history": models.get_weight_log(quiz_id, 3),
    }


@router.post("/api/quizzes/{quiz_id}/submit")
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
    reason = _adaptation_reason(rate)

    # Адаптация уровня пользователя.
    old_level = models.get_level(USER_ID)
    new_level = _compute_new_level(old_level, rate)

    if new_level != old_level:
        models.log_adaptation(
            USER_ID, quiz_id, old_level, new_level, reason
        )
        models.set_level(USER_ID, new_level)
        direction = "повышен" if new_level > old_level else "понижен"
        changes = f"Уровень {direction}: {old_level} → {new_level}"
    else:
        changes = f"Уровень не изменился: {old_level}"

    # Глобальная адаптация веса сложности самой викторины.
    old_weight = float(quiz["weight"])
    new_weight = _compute_new_weight(old_weight, rate)
    if new_weight != old_weight:
        models.update_quiz_weight(quiz_id, new_weight, reason)
        weight_changes = (
            f"Вес сложности: {old_weight:g} → {new_weight:g}"
        )
    else:
        weight_changes = f"Вес сложности не изменился: {old_weight:g}"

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
        "old_weight": round(old_weight, 2),
        "new_weight": round(new_weight, 2),
        "weight_changes": weight_changes,
        "review": review,
    }
