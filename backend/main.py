"""Quiz Factory — FastAPI-приложение.

Точка входа: создание приложения, CORS и подключение роутеров.
Сами роуты живут в пакете ``routers/``, схемы запросов — в ``schemas.py``,
доступ к данным — в пакете ``models/``.

Запуск: ``uvicorn main:app --reload`` из папки backend/.
"""

from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import models
from config import CORS_ORIGIN
from routers import admin, health, level, quizzes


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

app.include_router(health.router)
app.include_router(quizzes.router)
app.include_router(level.router)
app.include_router(admin.router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
