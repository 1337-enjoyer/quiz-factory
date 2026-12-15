"""Pydantic-схемы запросов Quiz Factory."""

from pydantic import BaseModel, Field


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
