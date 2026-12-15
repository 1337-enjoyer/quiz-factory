**User:**

<user_message>
Api маршруты, функции из models.py, Pydantic классы в отдельные файлы.
</user_message>
<environment_details>
# VSCode Visible Files
backend\main.py

# VSCode Open Tabs
frontend/src/App.jsx,backend/main.py

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
### New Output
INFO:     127.0.0.1:54933 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:54934 - "GET /api/quizzes?limit=20&offset=0&sort=easy_to_hard HTTP/1.1" 200 OK
INFO:     127.0.0.1:54935 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:59212 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:53291 - "GET /api/quizzes?limit=20&offset=0&sort=hard_to_easy HTTP/1.1" 200 OK
INFO:     127.0.0.1:49888 - "GET /api/quizzes?limit=20&offset=0&sort=level_first HTTP/1.1" 200 OK
INFO:     127.0.0.1:49887 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:49320 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:62525 - "GET /api/quizzes?limit=20&offset=0&sort=hard_to_easy HTTP/1.1" 200 OK
INFO:     127.0.0.1:62328 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:62329 - "GET /api/quizzes?limit=20&offset=0&sort=easy_to_hard HTTP/1.1" 200 OK
INFO:     127.0.0.1:63861 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:63862 - "GET /api/quizzes?limit=20&offset=0&sort=level_first HTTP/1.1" 200 OK
INFO:     127.0.0.1:62950 - "GET /api/quizzes/2 HTTP/1.1" 200 OK
INFO:     127.0.0.1:54808 - "GET /api/quizzes/2 HTTP/1.1" 200 OK
INFO:     127.0.0.1:56249 - "POST /api/quizzes/2/submit HTTP/1.1" 200 OK
INFO:     127.0.0.1:64866 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:62659 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:62660 - "GET /api/quizzes?limit=20&offset=0&sort=level_first HTTP/1.1" 200 OK
INFO:     127.0.0.1:53303 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:53305 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:53304 - "GET /api/quizzes?limit=20&offset=0&sort=easy_to_hard HTTP/1.1" 200 OK

## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T17:28:42.121Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>


# Current Workspace Directory (c:/Dev/quiz-factory) Files
AGENTS.md
README.md
backend/
backend/.env.example
backend/ai_service.py
backend/main.py
backend/models.py
backend/quiz.db
backend/requirements.txt
backend/seed_data.json
backend/seed_data.py
frontend/
frontend/.oxlintrc.json
frontend/index.html
frontend/package-lock.json
frontend/package.json
frontend/README.md
frontend/vite.config.js
frontend/public/favicon.svg
frontend/public/icons.svg
frontend/src/api.js
frontend/src/App.css
frontend/src/App.jsx
frontend/src/index.css
frontend/src/main.jsx
frontend/src/utils.js
frontend/src/assets/hero.png
frontend/src/assets/react.svg
frontend/src/assets/vite.svg
frontend/src/components/LevelPanel.jsx
frontend/src/components/QuizCard.jsx
frontend/src/components/QuizPlayer.jsx
frontend/src/components/QuizSortFilter.jsx
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
The user wants me to refactor: API routes, functions from models.py, and Pydantic classes into separate files. Let me first read the existing files to understand the current structure.

Let me read main.py and models.py.
Прочитаю текущие файлы, чтобы понять структуру перед рефакторингом.


[Tool Use: read_file]
Path: backend/main.py
Mode: slice
Offset: 1
Limit: 2000
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/models.py
Mode: slice
Offset: 1
Limit: 2000
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/ai_service.py
Mode: slice
Offset: 1
Limit: 2000
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/seed_data.py
Mode: slice
Offset: 1
Limit: 2000
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}

---

**User:**

[Tool]
File: backend/main.py
  1 | """Quiz Factory — FastAPI-приложение.
  2 | 
  3 | Роуты каталога викторин с адаптацией под уровень пользователя.
  4 | Запуск: ``uvicorn main:app --reload`` из папки backend/.
  5 | """
  6 | 
  7 | import os
  8 | from contextlib import asynccontextmanager
  9 | 
 10 | import uvicorn
 11 | from dotenv import load_dotenv
 12 | from fastapi import FastAPI, HTTPException
 13 | from fastapi.middleware.cors import CORSMiddleware
 14 | from pydantic import BaseModel, Field
 15 | 
 16 | import ai_service
 17 | import models
 18 | 
 19 | load_dotenv()
 20 | 
 21 | CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")
 22 | ADMIN_MODE = os.getenv("ADMIN_MODE", "false").strip().lower() == "true"
 23 | USER_ID = models.DEFAULT_USER_ID
 24 | 
 25 | # Порядок сложностей для сортировки каталога (от лёгких к сложным).
 26 | DIFFICULTY_ORDER = {"easy": 0, "medium": 1, "hard": 2}
 27 | 
 28 | # Режимы сортировки каталога викторин.
 29 | SORT_EASY_TO_HARD = "easy_to_hard"
 30 | SORT_HARD_TO_EASY = "hard_to_easy"
 31 | SORT_LEVEL_FIRST = "level_first"
 32 | SORT_OPTIONS = {SORT_EASY_TO_HARD, SORT_HARD_TO_EASY, SORT_LEVEL_FIRST}
 33 | 
 34 | 
 35 | @asynccontextmanager
 36 | async def lifespan(app: FastAPI):
 37 |     """Создаёт БД при старте приложения."""
 38 |     models.init_db()
 39 |     yield
 40 | 
 41 | 
 42 | app = FastAPI(title="Quiz Factory API", version="1.0.0", lifespan=lifespan)
 43 | 
 44 | app.add_middleware(
 45 |     CORSMiddleware,
 46 |     allow_origins=[CORS_ORIGIN],
 47 |     allow_credentials=True,
 48 |     allow_methods=["*"],
 49 |     allow_headers=["*"],
 50 | )
 51 | 
 52 | 
 53 | # --- Схемы запросов ----------------------------------------------------------
 54 | 
 55 | class AnswerItem(BaseModel):
 56 |     """Один ответ пользователя."""
 57 | 
 58 |     question_id: int
 59 |     selected: int
 60 | 
 61 | 
 62 | class SubmitRequest(BaseModel):
 63 |     """Тело запроса на прохождение викторины."""
 64 | 
 65 |     answers: list[AnswerItem] = Field(default_factory=list)
 66 | 
 67 | 
 68 | class GenerateRequest(BaseModel):
 69 |     """Тело запроса на генерацию викторины (админ)."""
 70 | 
 71 |     topic: str
 72 |     difficulty: str = "medium"
 73 |     count: int = 5
 74 |     title: str | None = None
 75 | 
 76 | 
 77 | # --- Адаптация ---------------------------------------------------------------
 78 | 
 79 | def _adaptation_reason(rate: float) -> str:
 80 |     """Причина изменения уровня для журнала."""
 81 |     return f"correct_rate={round(rate * 100)}%"
 82 | 
 83 | 
 84 | def _compute_new_level(old_level: int, rate: float) -> int:
 85 |     """Правила изменения уровня по доле правильных ответов."""
 86 |     if rate > 0.8:
 87 |         return min(models.MAX_LEVEL, old_level + 1)
 88 |     if rate < 0.5:
 89 |         return max(models.MIN_LEVEL, old_level - 1)
 90 |     return old_level
 91 | 
 92 | 
 93 | # --- Служебные роуты ---------------------------------------------------------
 94 | 
 95 | @app.get("/api/health")
 96 | def health() -> dict:
 97 |     """Проверка доступности сервиса."""
 98 |     return {"status": "ok", "admin_mode": ADMIN_MODE}
 99 | 
100 | 
101 | # --- Викторины ---------------------------------------------------------------
102 | 
103 | @app.get("/api/quizzes")
104 | def list_quizzes(
105 |     limit: int | None = None,
106 |     offset: int = 0,
107 |     sort: str = SORT_EASY_TO_HARD,
108 | ) -> list[dict]:
109 |     """Список викторин с выбором порядка сортировки.
110 | 
111 |     Режимы ``sort``:
112 | 
113 |     - ``easy_to_hard`` (по умолчанию) — от лёгких к сложным;
114 |     - ``hard_to_easy`` — от сложных к лёгким;
115 |     - ``level_first`` — сначала викторины, равные уровню пользователя
116 |       (``recommended=true``).
117 | 
118 |     Независимо от режима поле ``recommended`` показывает, подходит ли
119 |     викторина под текущий уровень. Внутри группы сверху оказываются
120 |     самые популярные (по числу прохождений ``plays``), затем свежие.
121 | 
122 |     ``limit`` и ``offset`` обеспечивают постраничную выдачу для
123 |     бесконечной прокрутки: фронтенд запрашивает по 20 штук.
124 |     """
125 |     if sort not in SORT_OPTIONS:
126 |         sort = SORT_EASY_TO_HARD
127 | 
128 |     level = models.get_level(USER_ID)
129 |     target = models.level_to_difficulty(level)
130 | 
131 |     quizzes = models.get_quizzes()
132 |     for quiz in quizzes:
133 |         quiz["recommended"] = quiz["difficulty"] == target
134 | 
135 |     # Сначала популярные и свежие (вторичный ключ), затем стабильная
136 |     # сортировка по основному критерию выбранного режима.
137 |     quizzes.sort(key=lambda q: (q["plays"], q["created_at"]), reverse=True)
138 |     if sort == SORT_HARD_TO_EASY:
139 |         quizzes.sort(
140 |             key=lambda q: DIFFICULTY_ORDER.get(q["difficulty"], 1),
141 |             reverse=True,
142 |         )
143 |     elif sort == SORT_LEVEL_FIRST:
144 |         quizzes.sort(key=lambda q: q["recommended"], reverse=True)
145 |     else:  # SORT_EASY_TO_HARD
146 |         quizzes.sort(key=lambda q: DIFFICULTY_ORDER.get(q["difficulty"], 1))
147 | 
148 |     if offset > 0:
149 |         quizzes = quizzes[offset:]
150 |     if limit is not None:
151 |         quizzes = quizzes[:limit]
152 | 
153 |     return [
154 |         {
155 |             "id": quiz["id"],
156 |             "topic": quiz["topic"],
157 |             "difficulty": quiz["difficulty"],
158 |             "title": quiz["title"],
159 |             "recommended": quiz["recommended"],
160 |             "question_count": quiz["question_count"],
161 |             "plays": quiz["plays"],
162 |             "created_at": quiz["created_at"],
163 |         }
164 |         for quiz in quizzes
165 |     ]
166 | 
167 | 
168 | @app.get("/api/quizzes/{quiz_id}")
169 | def get_quiz(quiz_id: int) -> dict:
170 |     """Викторина с вопросами без правильных ответов."""
171 |     quiz = models.get_quiz(quiz_id)
172 |     if quiz is None:
173 |         raise HTTPException(status_code=404, detail="Викторина не найдена")
174 | 
175 |     questions = models.get_questions(quiz_id, include_answers=False)
176 |     return {
177 |         "id": quiz["id"],
178 |         "topic": quiz["topic"],
179 |         "difficulty": quiz["difficulty"],
180 |         "title": quiz["title"],
181 |         "created_at": quiz["created_at"],
182 |         "questions": questions,
183 |     }
184 | 
185 | 
186 | @app.post("/api/quizzes/{quiz_id}/submit")
187 | def submit_quiz(quiz_id: int, payload: SubmitRequest) -> dict:
188 |     """Проверка ответов, сохранение результата и адаптация уровня."""
189 |     quiz = models.get_quiz(quiz_id)
190 |     if quiz is None:
191 |         raise HTTPException(status_code=404, detail="Викторина не найдена")
192 | 
193 |     questions = models.get_questions(quiz_id, include_answers=True)
194 |     if not questions:
195 |         raise HTTPException(
196 |             status_code=400, detail="В викторине нет вопросов"
197 |         )
198 | 
199 |     answers_map = {item.question_id: item.selected for item in payload.answers}
200 | 
201 |     total = len(questions)
202 |     correct = 0
203 |     review: list[dict] = []
204 |     for question in questions:
205 |         selected = answers_map.get(question["id"])
206 |         selected_index = int(selected) if selected is not None else -1
207 |         is_correct = selected_index == question["correct"]
208 |         if is_correct:
209 |             correct += 1
210 |         review.append(
211 |             {
212 |                 "question_id": question["id"],
213 |                 "question": question["question"],
214 |                 "options": question["options"],
215 |                 "correct": question["correct"],
216 |                 "selected": selected_index,
217 |                 "is_correct": is_correct,
218 |                 "explanation": question.get("explanation") or "",
219 |             }
220 |         )
221 | 
222 |     percent = round(correct / total * 100, 1)
223 |     rate = correct / total
224 | 
225 |     old_level = models.get_level(USER_ID)
226 |     new_level = _compute_new_level(old_level, rate)
227 |     reason = _adaptation_reason(rate)
228 | 
229 |     if new_level != old_level:
230 |         models.log_adaptation(
231 |             USER_ID, quiz_id, old_level, new_level, reason
232 |         )
233 |         models.set_level(USER_ID, new_level)
234 |         direction = "повышен" if new_level > old_level else "понижен"
235 |         changes = f"Уровень {direction}: {old_level} → {new_level}"
236 |     else:
237 |         changes = f"Уровень не изменился: {old_level}"
238 | 
239 |     models.save_result(quiz_id, USER_ID, total, correct)
240 | 
241 |     return {
242 |         "quiz_id": quiz_id,
243 |         "total": total,
244 |         "correct": correct,
245 |         "percent": percent,
246 |         "correct_rate": round(rate, 2),
247 |         "old_level": old_level,
248 |         "new_level": new_level,
249 |         "changes": changes,
250 |         "review": review,
251 |     }
252 | 
253 | 
254 | # --- Уровень и сброс ---------------------------------------------------------
255 | 
256 | @app.get("/api/level")
257 | def get_level() -> dict:
258 |     """Текущий уровень пользователя и последние 5 записей журнала."""
259 |     level = models.get_level(USER_ID)
260 |     return {
261 |         "user_id": USER_ID,
262 |         "level": level,
263 |         "difficulty": models.level_to_difficulty(level),
264 |         "log": models.get_adaptation_log(USER_ID, 5),
265 |     }
266 | 
267 | 
268 | @app.post("/api/reset")
269 | def reset() -> dict:
270 |     """Сброс уровня к 3 и очистка журнала адаптации."""
271 |     level = models.reset(USER_ID)
272 |     return {"level": level, "message": "Уровень сброшен к 3"}
273 | 
274 | 
275 | # --- Админ: генерация --------------------------------------------------------
276 | 
277 | @app.post("/api/admin/generate")
278 | def admin_generate(payload: GenerateRequest) -> dict:
279 |     """Генерация викторины через AI (только при ADMIN_MODE=true)."""
280 |     if not ADMIN_MODE:
281 |         raise HTTPException(
282 |             status_code=403, detail="ADMIN_MODE выключен"
283 |         )
284 | 
285 |     result = ai_service.generate_quiz(
286 |         topic=payload.topic,
287 |         difficulty=payload.difficulty,
288 |         count=payload.count,
289 |         title=payload.title,
290 |     )
291 | 
292 |     questions = result["questions"]
293 |     if not questions:
294 |         raise HTTPException(
295 |             status_code=502, detail="Не удалось сгенерировать вопросы"
296 |         )
297 | 
298 |     quiz_id = models.create_quiz(
299 |         topic=result["topic"],
300 |         difficulty=result["difficulty"],
301 |         title=result["title"],
302 |         questions=questions,
303 |     )
304 | 
305 |     return {
306 |         "id": quiz_id,
307 |         "topic": result["topic"],
308 |         "difficulty": result["difficulty"],
309 |         "title": result["title"],
310 |         "count": len(questions),
311 |         "source": result["source"],
312 |     }
313 | 
314 | 
315 | if __name__ == "__main__":
316 |     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
317 | 
[Tool]
File: backend/models.py
  1 | """Слой доступа к данным Quiz Factory.
  2 | 
  3 | Используется стандартный модуль ``sqlite3`` без ORM. Все таблицы создаются
  4 | автоматически при старте приложения. Работает единственный пользователь
  5 | ``user_id = 1`` (без аутентификации).
  6 | """
  7 | 
  8 | import json
  9 | import os
 10 | import sqlite3
 11 | from datetime import datetime, timezone
 12 | from pathlib import Path
 13 | 
 14 | from dotenv import load_dotenv
 15 | 
 16 | # Загружаем переменные окружения из backend/.env (если файл есть).
 17 | load_dotenv()
 18 | 
 19 | # --- Константы ---------------------------------------------------------------
 20 | 
 21 | # Единственный пользователь приложения.
 22 | DEFAULT_USER_ID = 1
 23 | 
 24 | # Стартовый и границы уровня.
 25 | DEFAULT_LEVEL = 3
 26 | MIN_LEVEL = 1
 27 | MAX_LEVEL = 5
 28 | 
 29 | # Абсолютный путь к БД: относительный DB_PATH считается от папки backend/.
 30 | _BASE_DIR = Path(__file__).resolve().parent
 31 | _db_path_env = os.getenv("DB_PATH", "quiz.db")
 32 | if os.path.isabs(_db_path_env):
 33 |     DB_PATH = _db_path_env
 34 | else:
 35 |     DB_PATH = str(_BASE_DIR / _db_path_env)
 36 | 
 37 | 
 38 | # --- Служебные функции -------------------------------------------------------
 39 | 
 40 | def _now() -> str:
 41 |     """Текущее время в ISO 8601 (UTC)."""
 42 |     return datetime.now(timezone.utc).isoformat()
 43 | 
 44 | 
 45 | def get_connection() -> sqlite3.Connection:
 46 |     """Новое соединение с БД (по одному на вызов — безопасно в потоках)."""
 47 |     conn = sqlite3.connect(DB_PATH)
 48 |     conn.row_factory = sqlite3.Row
 49 |     conn.execute("PRAGMA foreign_keys = ON")
 50 |     return conn
 51 | 
 52 | 
 53 | def init_db() -> None:
 54 |     """Создаёт таблицы и гарантирует наличие записи уровня пользователя."""
 55 |     conn = get_connection()
 56 |     try:
 57 |         conn.executescript(
 58 |             """
 59 |             CREATE TABLE IF NOT EXISTS quizzes (
 60 |                 id          INTEGER PRIMARY KEY AUTOINCREMENT,
 61 |                 topic       TEXT    NOT NULL,
 62 |                 difficulty  TEXT    NOT NULL,
 63 |                 title       TEXT    NOT NULL,
 64 |                 created_by  TEXT    NOT NULL DEFAULT 'admin',
 65 |                 created_at  TEXT    NOT NULL
 66 |             );
 67 | 
 68 |             CREATE TABLE IF NOT EXISTS questions (
 69 |                 id          INTEGER PRIMARY KEY AUTOINCREMENT,
 70 |                 quiz_id     INTEGER NOT NULL,
 71 |                 question    TEXT    NOT NULL,
 72 |                 options     TEXT    NOT NULL,   -- JSON-массив вариантов
 73 |                 correct     INTEGER NOT NULL,   -- индекс правильного варианта
 74 |                 explanation TEXT,
 75 |                 FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
 76 |             );
 77 | 
 78 |             CREATE TABLE IF NOT EXISTS quiz_results (
 79 |                 id         INTEGER PRIMARY KEY AUTOINCREMENT,
 80 |                 quiz_id    INTEGER NOT NULL,
 81 |                 user_id    INTEGER NOT NULL,
 82 |                 total      INTEGER NOT NULL,
 83 |                 correct    INTEGER NOT NULL,
 84 |                 created_at TEXT    NOT NULL,
 85 |                 FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
 86 |             );
 87 | 
 88 |             CREATE TABLE IF NOT EXISTS user_level (
 89 |                 user_id    INTEGER PRIMARY KEY,
 90 |                 level      INTEGER NOT NULL,
 91 |                 updated_at TEXT    NOT NULL
 92 |             );
 93 | 
 94 |             CREATE TABLE IF NOT EXISTS adaptation_log (
 95 |                 id         INTEGER PRIMARY KEY AUTOINCREMENT,
 96 |                 user_id    INTEGER NOT NULL,
 97 |                 quiz_id    INTEGER,
 98 |                 old_level  INTEGER NOT NULL,
 99 |                 new_level  INTEGER NOT NULL,
100 |                 reason     TEXT    NOT NULL,
101 |                 created_at TEXT    NOT NULL
102 |             );
103 |             """
104 |         )
105 |         conn.execute(
106 |             "INSERT OR IGNORE INTO user_level (user_id, level, updated_at) "
107 |             "VALUES (?, ?, ?)",
108 |             (DEFAULT_USER_ID, DEFAULT_LEVEL, _now()),
109 |         )
110 |         conn.commit()
111 |     finally:
112 |         conn.close()
113 | 
114 | 
115 | # --- Уровень пользователя ----------------------------------------------------
116 | 
117 | def get_level(user_id: int = DEFAULT_USER_ID) -> int:
118 |     """Возвращает текущий уровень пользователя (по умолчанию 3)."""
119 |     conn = get_connection()
120 |     try:
121 |         row = conn.execute(
122 |             "SELECT level FROM user_level WHERE user_id = ?", (user_id,)
123 |         ).fetchone()
124 |         return row["level"] if row else DEFAULT_LEVEL
125 |     finally:
126 |         conn.close()
127 | 
128 | 
129 | def set_level(user_id: int, level: int) -> None:
130 |     """Устанавливает уровень пользователя с ограничением 1..5."""
131 |     level = max(MIN_LEVEL, min(MAX_LEVEL, int(level)))
132 |     conn = get_connection()
133 |     try:
134 |         conn.execute(
135 |             """
136 |             INSERT INTO user_level (user_id, level, updated_at)
137 |             VALUES (?, ?, ?)
138 |             ON CONFLICT(user_id) DO UPDATE SET
139 |                 level = excluded.level,
140 |                 updated_at = excluded.updated_at
141 |             """,
142 |             (user_id, level, _now()),
143 |         )
144 |         conn.commit()
145 |     finally:
146 |         conn.close()
147 | 
148 | 
149 | def level_to_difficulty(level: int) -> str:
150 |     """Сопоставляет уровень пользователя и сложность викторины."""
151 |     if level <= 2:
152 |         return "easy"
153 |     if level == 3:
154 |         return "medium"
155 |     return "hard"
156 | 
157 | 
158 | def log_adaptation(
159 |     user_id: int,
160 |     quiz_id: int | None,
161 |     old_level: int,
162 |     new_level: int,
163 |     reason: str,
164 | ) -> None:
165 |     """Пишет запись в журнал адаптации."""
166 |     conn = get_connection()
167 |     try:
168 |         conn.execute(
169 |             """
170 |             INSERT INTO adaptation_log
171 |                 (user_id, quiz_id, old_level, new_level, reason, created_at)
172 |             VALUES (?, ?, ?, ?, ?, ?)
173 |             """,
174 |             (user_id, quiz_id, old_level, new_level, reason, _now()),
175 |         )
176 |         conn.commit()
177 |     finally:
178 |         conn.close()
179 | 
180 | 
181 | def get_adaptation_log(
182 |     user_id: int = DEFAULT_USER_ID, limit: int = 5
183 | ) -> list[dict]:
184 |     """Последние ``limit`` записей журнала адаптации (сначала новые)."""
185 |     conn = get_connection()
186 |     try:
187 |         rows = conn.execute(
188 |             """
189 |             SELECT id, user_id, quiz_id, old_level, new_level,
190 |                    reason, created_at
191 |             FROM adaptation_log
192 |             WHERE user_id = ?
193 |             ORDER BY id DESC
194 |             LIMIT ?
195 |             """,
196 |             (user_id, limit),
197 |         ).fetchall()
198 |         return [dict(row) for row in rows]
199 |     finally:
200 |         conn.close()
201 | 
202 | 
203 | def reset(user_id: int = DEFAULT_USER_ID) -> int:
204 |     """Сбрасывает уровень к 3 и очищает журнал адаптации."""
205 |     conn = get_connection()
206 |     try:
207 |         conn.execute(
208 |             "DELETE FROM adaptation_log WHERE user_id = ?", (user_id,)
209 |         )
210 |         conn.execute(
211 |             "INSERT INTO user_level (user_id, level, updated_at) "
212 |             "VALUES (?, ?, ?) "
213 |             "ON CONFLICT(user_id) DO UPDATE SET "
214 |             "level = excluded.level, updated_at = excluded.updated_at",
215 |             (user_id, DEFAULT_LEVEL, _now()),
216 |         )
217 |         conn.commit()
218 |         return DEFAULT_LEVEL
219 |     finally:
220 |         conn.close()
221 | 
222 | 
223 | # --- Викторины и вопросы -----------------------------------------------------
224 | 
225 | def create_quiz(
226 |     topic: str,
227 |     difficulty: str,
228 |     title: str,
229 |     questions: list[dict],
230 |     created_by: str = "admin",
231 | ) -> int:
232 |     """Создаёт викторину с вопросами и возвращает её id.
233 | 
234 |     ``questions`` — список словарей вида
235 |     ``{"question": str, "options": list[str], "correct": int,
236 |     "explanation": str}``.
237 |     """
238 |     conn = get_connection()
239 |     try:
240 |         cursor = conn.execute(
241 |             """
242 |             INSERT INTO quizzes
243 |                 (topic, difficulty, title, created_by, created_at)
244 |             VALUES (?, ?, ?, ?, ?)
245 |             """,
246 |             (topic, difficulty, title, created_by, _now()),
247 |         )
248 |         quiz_id = cursor.lastrowid or 0
249 |         for q in questions:
250 |             conn.execute(
251 |                 """
252 |                 INSERT INTO questions
253 |                     (quiz_id, question, options, correct, explanation)
254 |                 VALUES (?, ?, ?, ?, ?)
255 |                 """,
256 |                 (
257 |                     quiz_id,
258 |                     q["question"],
259 |                     json.dumps(q["options"], ensure_ascii=False),
260 |                     int(q["correct"]),
261 |                     q.get("explanation", ""),
262 |                 ),
263 |             )
264 |         conn.commit()
265 |         return quiz_id
266 |     finally:
267 |         conn.close()
268 | 
269 | 
270 | def get_quizzes() -> list[dict]:
271 |     """Все викторины с количеством вопросов и числом прохождений.
272 | 
273 |     ``plays`` — количество записей в ``quiz_results`` для викторины, т.е.
274 |     мера популярности. ``COUNT(DISTINCT ...)`` защищает от дублирования
275 |     строк из-за двух LEFT JOIN.
276 |     """
277 |     conn = get_connection()
278 |     try:
279 |         rows = conn.execute(
280 |             """
281 |             SELECT q.id, q.topic, q.difficulty, q.title, q.created_by,
282 |                    q.created_at,
283 |                    COUNT(DISTINCT qu.id) AS question_count,
284 |                    COUNT(DISTINCT r.id)  AS plays
285 |             FROM quizzes q
286 |             LEFT JOIN questions qu ON qu.quiz_id = q.id
287 |             LEFT JOIN quiz_results r ON r.quiz_id = q.id
288 |             GROUP BY q.id
289 |             ORDER BY q.created_at DESC, q.id DESC
290 |             """
291 |         ).fetchall()
292 |         return [dict(row) for row in rows]
293 |     finally:
294 |         conn.close()
295 | 
296 | 
297 | def get_quiz(quiz_id: int) -> dict | None:
298 |     """Метаданные викторины по id или ``None``."""
299 |     conn = get_connection()
300 |     try:
301 |         row = conn.execute(
302 |             "SELECT id, topic, difficulty, title, created_by, created_at "
303 |             "FROM quizzes WHERE id = ?",
304 |             (quiz_id,),
305 |         ).fetchone()
306 |         return dict(row) if row else None
307 |     finally:
308 |         conn.close()
309 | 
310 | 
311 | def get_questions(quiz_id: int, include_answers: bool = False) -> list[dict]:
312 |     """Вопросы викторины.
313 | 
314 |     При ``include_answers=False`` правильные ответы и пояснения не отдаются
315 |     (для клиента); при ``True`` возвращаются полностью (для проверки).
316 |     """
317 |     conn = get_connection()
318 |     try:
319 |         rows = conn.execute(
320 |             "SELECT id, question, options, correct, explanation "
321 |             "FROM questions WHERE quiz_id = ? ORDER BY id",
322 |             (quiz_id,),
323 |         ).fetchall()
324 |     finally:
325 |         conn.close()
326 | 
327 |     result: list[dict] = []
328 |     for row in rows:
329 |         item = {
330 |             "id": row["id"],
331 |             "question": row["question"],
332 |             "options": json.loads(row["options"]),
333 |         }
334 |         if include_answers:
335 |             item["correct"] = row["correct"]
336 |             item["explanation"] = row["explanation"]
337 |         result.append(item)
338 |     return result
339 | 
340 | 
341 | def save_result(quiz_id: int, user_id: int, total: int, correct: int) -> int:
342 |     """Сохраняет результат прохождения, возвращает id записи."""
343 |     conn = get_connection()
344 |     try:
345 |         cursor = conn.execute(
346 |             """
347 |             INSERT INTO quiz_results
348 |                 (quiz_id, user_id, total, correct, created_at)
349 |             VALUES (?, ?, ?, ?, ?)
350 |             """,
351 |             (quiz_id, user_id, total, correct, _now()),
352 |         )
353 |         conn.commit()
354 |         return cursor.lastrowid or 0
355 |     finally:
356 |         conn.close()
357 | 
[Tool]
File: backend/ai_service.py
  1 | """Генерация вопросов викторин.
  2 | 
  3 | Основной источник — DeepSeek (OpenAI-совместимый API через proxyapi.ru).
  4 | Если токен не задан или запрос к AI не удался, используется fallback —
  5 | OpenTDB (https://opentdb.com). Модуль не зависит от FastAPI.
  6 | """
  7 | 
  8 | import html
  9 | import json
 10 | import os
 11 | import random
 12 | import re
 13 | 
 14 | import httpx
 15 | from dotenv import load_dotenv
 16 | 
 17 | load_dotenv()
 18 | 
 19 | API_TOKEN = os.getenv("API_TOKEN", "").strip()
 20 | BASE_URL = os.getenv("BASE_URL", "https://proxyapi.ru/").strip()
 21 | AI_MODEL = os.getenv("AI_MODEL", "deepseek-v4-flash").strip()
 22 | AI_TIMEOUT = float(os.getenv("AI_TIMEOUT", "60"))
 23 | AI_TEMPERATURE = float(os.getenv("AI_TEMPERATURE", "0.7"))
 24 | OPENTDB_URL = os.getenv(
 25 |     "OPENTDB_URL", "https://opentdb.com/api.php"
 26 | ).strip()
 27 | 
 28 | DIFFICULTIES = ("easy", "medium", "hard")
 29 | DEFAULT_DIFFICULTY = "medium"
 30 | 
 31 | 
 32 | def normalize_difficulty(difficulty: str | None) -> str:
 33 |     """Приводит сложность к одному из допустимых значений."""
 34 |     value = (difficulty or "").strip().lower()
 35 |     return value if value in DIFFICULTIES else DEFAULT_DIFFICULTY
 36 | 
 37 | 
 38 | def generate_quiz(
 39 |     topic: str,
 40 |     difficulty: str,
 41 |     count: int,
 42 |     title: str | None = None,
 43 | ) -> dict:
 44 |     """Генерирует викторину и возвращает её описание.
 45 | 
 46 |     Возвращаемый словарь:
 47 |     ``{"topic", "difficulty", "title", "source", "questions"}``,
 48 |     где ``questions`` — список словарей
 49 |     ``{"question", "options", "correct", "explanation"}``.
 50 |     """
 51 |     topic = (topic or "Общие знания").strip()
 52 |     difficulty = normalize_difficulty(difficulty)
 53 |     count = max(1, min(20, int(count or 5)))
 54 |     title = (title or "").strip() or f"{topic} — {difficulty}"
 55 | 
 56 |     questions = _generate_with_deepseek(topic, difficulty, count)
 57 |     source = "deepseek"
 58 | 
 59 |     if not questions:
 60 |         questions = _generate_with_opentdb(topic, difficulty, count)
 61 |         source = "opentdb"
 62 | 
 63 |     return {
 64 |         "topic": topic,
 65 |         "difficulty": difficulty,
 66 |         "title": title,
 67 |         "source": source,
 68 |         "questions": questions,
 69 |     }
 70 | 
 71 | 
 72 | # --- DeepSeek ----------------------------------------------------------------
 73 | 
 74 | def _chat_endpoint(base_url: str) -> str:
 75 |     """URL chat/completions для OpenAI-совместимого API."""
 76 |     return base_url.rstrip("/") + "/v1/chat/completions"
 77 | 
 78 | 
 79 | def _build_messages(topic: str, difficulty: str, count: int) -> list[dict]:
 80 |     """Формирует сообщения для чат-модели."""
 81 |     system = (
 82 |         "Ты генератор викторин. Отвечай строго валидным JSON без пояснений "
 83 |         "и без markdown-разметки."
 84 |     )
 85 |     user = (
 86 |         f"Сгенерируй викторину на тему «{topic}» сложности {difficulty}.\n"
 87 |         f"Ровно {count} вопросов. Верни JSON-массив объектов со полями:\n"
 88 |         '"question" — текст вопроса (строка),\n'
 89 |         '"options" — массив из 4 вариантов ответа (строки),\n'
 90 |         '"correct" — индекс правильного варианта (0..3),\n'
 91 |         '"explanation" — краткое пояснение правильного ответа (строка).\n'
 92 |         "Вопросы не должны повторяться."
 93 |     )
 94 |     return [
 95 |         {"role": "system", "content": system},
 96 |         {"role": "user", "content": user},
 97 |     ]
 98 | 
 99 | 
100 | def _generate_with_deepseek(
101 |     topic: str, difficulty: str, count: int
102 | ) -> list[dict]:
103 |     """Запрос к DeepSeek. При любой ошибке возвращает пустой список."""
104 |     if not API_TOKEN:
105 |         return []
106 | 
107 |     payload = {
108 |         "model": AI_MODEL,
109 |         "messages": _build_messages(topic, difficulty, count),
110 |         "temperature": AI_TEMPERATURE,
111 |     }
112 |     headers = {
113 |         "Authorization": f"Bearer {API_TOKEN}",
114 |         "Content-Type": "application/json",
115 |     }
116 | 
117 |     try:
118 |         response = httpx.post(
119 |             _chat_endpoint(BASE_URL),
120 |             json=payload,
121 |             headers=headers,
122 |             timeout=AI_TIMEOUT,
123 |         )
124 |         response.raise_for_status()
125 |         data = response.json()
126 |         content = data["choices"][0]["message"]["content"]
127 |         return _parse_questions(content, count)
128 |     except (httpx.HTTPError, KeyError, ValueError, TypeError):
129 |         return []
130 | 
131 | 
132 | def _parse_questions(text: str, count: int) -> list[dict]:
133 |     """Извлекает JSON-массив вопросов из ответа модели."""
134 |     if not text:
135 |         return []
136 | 
137 |     cleaned = text.strip()
138 |     # Убираем markdown-обёртку ```json ... ```
139 |     cleaned = re.sub(r"^```(?:json)?", "", cleaned).strip()
140 |     cleaned = re.sub(r"```$", "", cleaned).strip()
141 | 
142 |     # Берём фрагмент от первой '[' до последней ']'.
143 |     start = cleaned.find("[")
144 |     end = cleaned.rfind("]")
145 |     if start == -1 or end == -1 or end < start:
146 |         return []
147 | 
148 |     try:
149 |         raw = json.loads(cleaned[start:end + 1])
150 |     except json.JSONDecodeError:
151 |         return []
152 | 
153 |     if not isinstance(raw, list):
154 |         return []
155 | 
156 |     return _normalize_questions(raw, count)
157 | 
158 | 
159 | def _normalize_questions(raw: list, count: int) -> list[dict]:
160 |     """Валидирует и нормализует список вопросов."""
161 |     result: list[dict] = []
162 |     for item in raw:
163 |         if not isinstance(item, dict):
164 |             continue
165 |         question = str(item.get("question", "")).strip()
166 |         options = item.get("options")
167 |         if not question or not isinstance(options, list):
168 |             continue
169 |         options = [str(opt).strip() for opt in options if str(opt).strip()]
170 |         if len(options) < 2:
171 |             continue
172 |         try:
173 |             correct = int(item.get("correct", 0))
174 |         except (TypeError, ValueError):
175 |             correct = 0
176 |         if correct < 0 or correct >= len(options):
177 |             correct = 0
178 |         result.append(
179 |             {
180 |                 "question": question,
181 |                 "options": options,
182 |                 "correct": correct,
183 |                 "explanation": str(item.get("explanation", "")).strip(),
184 |             }
185 |         )
186 |         if len(result) >= count:
187 |             break
188 |     return result
189 | 
190 | 
191 | # --- OpenTDB (fallback) ------------------------------------------------------
192 | 
193 | def _generate_with_opentdb(
194 |     topic: str, difficulty: str, count: int
195 | ) -> list[dict]:
196 |     """Резервная генерация через OpenTDB. Ошибки гасятся в пустой список."""
197 |     params = {"amount": count, "type": "multiple"}
198 |     if difficulty in DIFFICULTIES:
199 |         params["difficulty"] = difficulty
200 | 
201 |     try:
202 |         response = httpx.get(
203 |             OPENTDB_URL, params=params, timeout=AI_TIMEOUT
204 |         )
205 |         response.raise_for_status()
206 |         data = response.json()
207 |     except (httpx.HTTPError, ValueError):
208 |         return []
209 | 
210 |     results = data.get("results")
211 |     if not isinstance(results, list):
212 |         return []
213 | 
214 |     questions: list[dict] = []
215 |     for item in results:
216 |         question = html.unescape(str(item.get("question", ""))).strip()
217 |         correct_answer = html.unescape(
218 |             str(item.get("correct_answer", ""))
219 |         ).strip()
220 |         incorrect = [
221 |             html.unescape(str(a)).strip()
222 |             for a in item.get("incorrect_answers", [])
223 |         ]
224 |         if not question or not correct_answer or not incorrect:
225 |             continue
226 | 
227 |         options = [correct_answer, *incorrect]
228 |         random.shuffle(options)
229 |         correct = options.index(correct_answer)
230 | 
231 |         questions.append(
232 |             {
233 |                 "question": question,
234 |                 "options": options,
235 |                 "correct": correct,
236 |                 "explanation": f"Правильный ответ: {correct_answer}",
237 |             }
238 |         )
239 |         if len(questions) >= count:
240 |             break
241 | 
242 |     return questions
243 | 
[Tool]
File: backend/seed_data.py
  1 | """Тестовые данные для MVP Quiz Factory.
  2 | 
  3 | Скрипт заполняет базу данных 9 викторинами (3 популярные темы × 3 уровня
  4 | сложности) и выгружает те же данные в отдельный JSON-файл.
  5 | 
  6 | Запуск из папки backend/:
  7 |     python seed_data.py            # добавить отсутствующие викторины
  8 |     python seed_data.py --reset    # очистить викторины и залить заново
  9 | """
 10 | 
 11 | import argparse
 12 | import json
 13 | from pathlib import Path
 14 | 
 15 | import models
 16 | 
 17 | _BASE_DIR = Path(__file__).resolve().parent
 18 | JSON_PATH = _BASE_DIR / "seed_data.json"
 19 | 
 20 | 
 21 | # --- Данные ------------------------------------------------------------------
 22 | # Три популярные темы: Космос, История России, Программирование.
 23 | # По каждой теме — три викторины разной сложности (easy / medium / hard).
 24 | 
 25 | SEED_QUIZZES: list[dict] = [
 26 |     # === Космос =============================================================
 27 |     {
 28 |         "topic": "Космос",
 29 |         "difficulty": "easy",
 30 |         "title": "Космос для начинающих",
 31 |         "questions": [
 32 |             {
 33 |                 "question": "Какая планета Солнечной системы самая большая?",
 34 |                 "options": ["Сатурн", "Юпитер", "Нептун", "Земля"],
 35 |                 "correct": 1,
 36 |                 "explanation": (
 37 |                     "Юпитер — крупнейшая планета Солнечной системы."
 38 |                 ),
 39 |             },
 40 |             {
 41 |                 "question": "Сколько планет в Солнечной системе?",
 42 |                 "options": ["8", "9", "7", "10"],
 43 |                 "correct": 0,
 44 |                 "explanation": "С 2006 года официально 8 планет.",
 45 |             },
 46 |             {
 47 |                 "question": "Как называется естественный спутник Земли?",
 48 |                 "options": ["Титан", "Фобос", "Луна", "Европа"],
 49 |                 "correct": 2,
 50 |                 "explanation": (
 51 |                     "Луна — единственный естественный спутник Земли."
 52 |                 ),
 53 |             },
 54 |             {
 55 |                 "question": "Какая звезда ближайшая к Земле?",
 56 |                 "options": [
 57 |                     "Сириус",
 58 |                     "Полярная",
 59 |                     "Проксима Центавра",
 60 |                     "Солнце",
 61 |                 ],
 62 |                 "correct": 3,
 63 |                 "explanation": "Солнце — ближайшая к Земле звезда.",
 64 |             },
 65 |             {
 66 |                 "question": "Какую планету называют «красной планетой»?",
 67 |                 "options": ["Венера", "Марс", "Меркурий", "Юпитер"],
 68 |                 "correct": 1,
 69 |                 "explanation": (
 70 |                     "Марс имеет красноватый цвет из-за оксида железа."
 71 |                 ),
 72 |             },
 73 |         ],
 74 |     },
 75 |     {
 76 |         "topic": "Космос",
 77 |         "difficulty": "medium",
 78 |         "title": "Космос: средний уровень",
 79 |         "questions": [
 80 |             {
 81 |                 "question": "Кто первым вышел в открытый космос?",
 82 |                 "options": [
 83 |                     "Юрий Гагарин",
 84 |                     "Алексей Леонов",
 85 |                     "Нил Армстронг",
 86 |                     "Базз Олдрин",
 87 |                 ],
 88 |                 "correct": 1,
 89 |                 "explanation": "Алексей Леонов — 18 марта 1965 года.",
 90 |             },
 91 |             {
 92 |                 "question": "Как называется наша галактика?",
 93 |                 "options": [
 94 |                     "Андромеда",
 95 |                     "Треугольник",
 96 |                     "Млечный Путь",
 97 |                     "Большое Магелланово Облако",
 98 |                 ],
 99 |                 "correct": 2,
100 |                 "explanation": "Наша галактика — Млечный Путь.",
101 |             },
102 |             {
103 |                 "question": (
104 |                     "Какая планета вращается вокруг Солнца «лёжа на боку»?"
105 |                 ),
106 |                 "options": ["Уран", "Венера", "Нептун", "Марс"],
107 |                 "correct": 0,
108 |                 "explanation": "Наклон оси Урана около 98°.",
109 |             },
110 |             {
111 |                 "question": "Что такое световой год?",
112 |                 "options": [
113 |                     "Время, за которое свет доходит до Земли",
114 |                     "Расстояние, которое свет проходит за год",
115 |                     "Период обращения Земли вокруг Солнца",
116 |                     "Единица измерения яркости звезды",
117 |                 ],
118 |                 "correct": 1,
119 |                 "explanation": (
120 |                     "Световой год — единица расстояния, ~9,46 трлн км."
121 |                 ),
122 |             },
123 |             {
124 |                 "question": "Какой газ преобладает в атмосфере Венеры?",
125 |                 "options": ["Кислород", "Азот", "Углекислый газ", "Водород"],
126 |                 "correct": 2,
127 |                 "explanation": "Атмосфера Венеры на ~96% состоит из CO₂.",
128 |             },
129 |         ],
130 |     },
131 |     {
132 |         "topic": "Космос",
133 |         "difficulty": "hard",
134 |         "title": "Космос: для знатоков",
135 |         "questions": [
136 |             {
137 |                 "question": (
138 |                     "Как называется теория происхождения Вселенной "
139 |                     "из сверхплотного состояния?"
140 |                 ),
141 |                 "options": [
142 |                     "Теория стационарного состояния",
143 |                     "Большой взрыв",
144 |                     "Теория струн",
145 |                     "Гипотеза панспермии",
146 |                 ],
147 |                 "correct": 1,
148 |                 "explanation": "Теория Большого взрыва.",
149 |             },
150 |             {
151 |                 "question": (
152 |                     "Какой аппарат первым совершил мягкую посадку на Марс?"
153 |                 ),
154 |                 "options": ["Марс-3", "Viking 1", "Curiosity", "Perseverance"],
155 |                 "correct": 0,
156 |                 "explanation": "Советский «Марс-3» в 1971 году.",
157 |             },
158 |             {
159 |                 "question": "Что такое горизонт событий чёрной дыры?",
160 |                 "options": [
161 |                     "Поверхность чёрной дыры",
162 |                     "Граница, за которой ничего не может вернуться",
163 |                     "Центр чёрной дыры",
164 |                     "Зона аккреционного диска",
165 |                 ],
166 |                 "correct": 1,
167 |                 "explanation": "Граница невозврата, включая свет.",
168 |             },
169 |             {
170 |                 "question": (
171 |                     "Как называется увеличение длины волны света "
172 |                     "от удаляющихся объектов?"
173 |                 ),
174 |                 "options": [
175 |                     "Красное смещение",
176 |                     "Синее смещение",
177 |                     "Реликтовое излучение",
178 |                     "Аберрация света",
179 |                 ],
180 |                 "correct": 0,
181 |                 "explanation": "Красное смещение (эффект Доплера).",
182 |             },
183 |             {
184 |                 "question": "Какова примерная скорость света в вакууме?",
185 |                 "options": [
186 |                     "30 000 км/с",
187 |                     "150 000 км/с",
188 |                     "300 000 км/с",
189 |                     "1 000 000 км/с",
190 |                 ],
191 |                 "correct": 2,
192 |                 "explanation": (
193 |                     "≈299 792 км/с, округлённо 300 000 км/с."
194 |                 ),
195 |             },
196 |         ],
197 |     },
198 |     # === История России =====================================================
199 |     {
200 |         "topic": "История России",
201 |         "difficulty": "easy",
202 |         "title": "История России: основы",
203 |         "questions": [
204 |             {
205 |                 "question": "В каком году произошло Крещение Руси?",
206 |                 "options": ["862", "988", "1054", "1147"],
207 |                 "correct": 1,
208 |                 "explanation": (
209 |                     "Крещение Руси при князе Владимире — 988 год."
210 |                 ),
211 |             },
212 |             {
213 |                 "question": "Кто был первым царём всея Руси?",
214 |                 "options": [
215 |                     "Пётр I",
216 |                     "Иван IV Грозный",
217 |                     "Иван III",
218 |                     "Борис Годунов",
219 |                 ],
220 |                 "correct": 1,
221 |                 "explanation": "Иван IV венчался на царство в 1547 году.",
222 |             },
223 |             {
224 |                 "question": "В каком году был основан Санкт-Петербург?",
225 |                 "options": ["1703", "1712", "1721", "1699"],
226 |                 "correct": 0,
227 |                 "explanation": "Город основан Петром I в 1703 году.",
228 |             },
229 |             {
230 |                 "question": "Кто считается основателем Москвы?",
231 |                 "options": [
232 |                     "Владимир Мономах",
233 |                     "Юрий Долгорукий",
234 |                     "Андрей Боголюбский",
235 |                     "Иван Калита",
236 |                 ],
237 |                 "correct": 1,
238 |                 "explanation": (
239 |                     "Юрий Долгорукий, первое упоминание — 1147 год."
240 |                 ),
241 |             },
242 |             {
243 |                 "question": "Какое событие произошло в 1861 году?",
244 |                 "options": [
245 |                     "Отмена крепостного права",
246 |                     "Отечественная война",
247 |                     "Восстание декабристов",
248 |                     "Основание Москвы",
249 |                 ],
250 |                 "correct": 0,
251 |                 "explanation": (
252 |                     "Манифест Александра II об отмене крепостного права."
253 |                 ),
254 |             },
255 |         ],
256 |     },
257 |     {
258 |         "topic": "История России",
259 |         "difficulty": "medium",
260 |         "title": "История России: ключевые события",
261 |         "questions": [
262 |             {
263 |                 "question": "В каком году произошла Полтавская битва?",
264 |                 "options": ["1700", "1709", "1721", "1725"],
265 |                 "correct": 1,
266 |                 "explanation": "Полтавская битва — 27 июня 1709 года.",
267 |             },
268 |             {
269 |                 "question": (
270 |                     "Кто возглавил Второе народное ополчение 1612 года?"
271 |                 ),
272 |                 "options": [
273 |                     "Кузьма Минин и Дмитрий Пожарский",
274 |                     "Иван Болотников",
275 |                     "Степан Разин",
276 |                     "Емельян Пугачёв",
277 |                 ],
278 |                 "correct": 0,
279 |                 "explanation": "Минин и Пожарский освободили Москву.",
280 |             },
281 |             {
282 |                 "question": "В каком году состоялась Куликовская битва?",
283 |                 "options": ["1240", "1380", "1480", "1552"],
284 |                 "correct": 1,
285 |                 "explanation": "Куликовская битва — 1380 год.",
286 |             },
287 |             {
288 |                 "question": (
289 |                     "Какая война завершилась Брестским миром в 1918 году?"
290 |                 ),
291 |                 "options": [
292 |                     "Русско-японская",
293 |                     "Первая мировая",
294 |                     "Крымская",
295 |                     "Гражданская",
296 |                 ],
297 |                 "correct": 1,
298 |                 "explanation": (
299 |                     "Брестский мир вывел Россию из Первой мировой войны."
300 |                 ),
301 |             },
302 |             {
303 |                 "question": "Кто был первым президентом России?",
304 |                 "options": [
305 |                     "Михаил Горбачёв",
306 |                     "Борис Ельцин",
307 |                     "Владимир Путин",
308 |                     "Николай Рыжков",
309 |                 ],
310 |                 "correct": 1,
311 |                 "explanation": "Борис Ельцин, избран в 1991 году.",
312 |             },
313 |         ],
314 |     },
315 |     {
316 |         "topic": "История России",
317 |         "difficulty": "hard",
318 |         "title": "История России: даты и детали",
319 |         "questions": [
320 |             {
321 |                 "question": "В каком году было принято Соборное уложение?",
322 |                 "options": ["1497", "1550", "1649", "1714"],
323 |                 "correct": 2,
324 |                 "explanation": (
325 |                     "Соборное уложение царя Алексея Михайловича — 1649 год."
326 |                 ),
327 |             },
328 |             {
329 |                 "question": (
330 |                     "Кто провёл денежную реформу 1897 года "
331 |                     "(введение золотого рубля)?"
332 |                 ),
333 |                 "options": [
334 |                     "Пётр Столыпин",
335 |                     "Сергей Витте",
336 |                     "Николай Бунге",
337 |                     "Иван Вышнеградский",
338 |                 ],
339 |                 "correct": 1,
340 |                 "explanation": (
341 |                     "Реформу провёл министр финансов Сергей Витте."
342 |                 ),
343 |             },
344 |             {
345 |                 "question": (
346 |                     "Как назывался мирный договор, завершивший "
347 |                     "Русско-японскую войну 1905 года?"
348 |                 ),
349 |                 "options": [
350 |                     "Портсмутский мир",
351 |                     "Брестский мир",
352 |                     "Сан-Стефанский мир",
353 |                     "Парижский мир",
354 |                 ],
355 |                 "correct": 0,
356 |                 "explanation": "Портсмутский мир 1905 года.",
357 |             },
358 |             {
359 |                 "question": "В каком году произошло восстание декабристов?",
360 |                 "options": ["1812", "1825", "1861", "1881"],
361 |                 "correct": 1,
362 |                 "explanation": (
363 |                     "Восстание на Сенатской площади — 14 декабря 1825 года."
364 |                 ),
365 |             },
366 |             {
367 |                 "question": (
368 |                     "Кто возглавил Временное правительство с июля 1917 года?"
369 |                 ),
370 |                 "options": [
371 |                     "Георгий Львов",
372 |                     "Александр Керенский",
373 |                     "Павел Милюков",
374 |                     "Александр Гучков",
375 |                 ],
376 |                 "correct": 1,
377 |                 "explanation": (
378 |                     "Александр Керенский возглавил правительство в 1917."
379 |                 ),
380 |             },
381 |         ],
382 |     },
383 |     # === Программирование ===================================================
384 |     {
385 |         "topic": "Программирование",
386 |         "difficulty": "easy",
387 |         "title": "Программирование для новичков",
388 |         "questions": [
389 |             {
390 |                 "question": "Что такое HTML?",
391 |                 "options": [
392 |                     "Язык разметки гипертекста",
393 |                     "Язык программирования",
394 |                     "База данных",
395 |                     "Протокол передачи данных",
396 |                 ],
397 |                 "correct": 0,
398 |                 "explanation": "HTML — HyperText Markup Language.",
399 |             },
400 |             {
401 |                 "question": (
402 |                     "Какая структура данных работает по принципу "
403 |                     "«первым пришёл — первым вышел»?"
404 |                 ),
405 |                 "options": ["Стек", "Очередь", "Дерево", "Граф"],
406 |                 "correct": 1,
407 |                 "explanation": "Очередь (FIFO).",
408 |             },
409 |             {
410 |                 "question": "Что такое Git?",
411 |                 "options": [
412 |                     "Система контроля версий",
413 |                     "Текстовый редактор",
414 |                     "Операционная система",
415 |                     "База данных",
416 |                 ],
417 |                 "correct": 0,
418 |                 "explanation": (
419 |                     "Git — распределённая система контроля версий."
420 |                 ),
421 |             },
422 |             {
423 |                 "question": (
424 |                     "Какой язык программирования выполняется в браузере?"
425 |                 ),
426 |                 "options": ["Python", "Java", "JavaScript", "C++"],
427 |                 "correct": 2,
428 |                 "explanation": "JavaScript выполняется в браузере.",
429 |             },
430 |             {
431 |                 "question": (
432 |                     "Какое значение возвращает функция в Python, "
433 |                     "если ничего не вернула явно?"
434 |                 ),
435 |                 "options": ["0", "None", "null", "undefined"],
436 |                 "correct": 1,
437 |                 "explanation": "В Python это None.",
438 |             },
439 |         ],
440 |     },
441 |     {
442 |         "topic": "Программирование",
443 |         "difficulty": "medium",
444 |         "title": "Программирование: основы разработки",
445 |         "questions": [
446 |             {
447 |                 "question": "Что такое рекурсия?",
448 |                 "options": [
449 |                     "Вызов функцией самой себя",
450 |                     "Бесконечный цикл",
451 |                     "Копирование массива",
452 |                     "Сортировка данных",
453 |                 ],
454 |                 "correct": 0,
455 |                 "explanation": "Рекурсия — вызов функцией самой себя.",
456 |             },
457 |             {
458 |                 "question": (
459 |                     "Какая структура данных работает по принципу LIFO?"
460 |                 ),
461 |                 "options": [
462 |                     "Очередь",
463 |                     "Стек",
464 |                     "Связный список",
465 |                     "Хеш-таблица",
466 |                 ],
467 |                 "correct": 1,
468 |                 "explanation": "Стек (Last In — First Out).",
469 |             },
470 |             {
471 |                 "question": "Что означает HTTP-код 404?",
472 |                 "options": [
473 |                     "Ошибка сервера",
474 |                     "Успешно",
475 |                     "Не найдено",
476 |                     "Нет доступа",
477 |                 ],
478 |                 "correct": 2,
479 |                 "explanation": "404 Not Found.",
480 |             },
481 |             {
482 |                 "question": (
483 |                     "Какая из перечисленных баз данных является реляционной?"
484 |                 ),
485 |                 "options": ["MongoDB", "Redis", "PostgreSQL", "Neo4j"],
486 |                 "correct": 2,
487 |                 "explanation": "PostgreSQL — реляционная СУБД.",
488 |             },
489 |             {
490 |                 "question": "Что такое Big-O нотация?",
491 |                 "options": [
492 |                     "Оценка сложности алгоритма",
493 |                     "Тип данных",
494 |                     "Формат файла",
495 |                     "Паттерн проектирования",
496 |                 ],
497 |                 "correct": 0,
498 |                 "explanation": "Big-O описывает асимптотическую сложность.",
499 |             },
500 |         ],
501 |     },
502 |     {
503 |         "topic": "Программирование",
504 |         "difficulty": "hard",
505 |         "title": "Программирование: продвинутые темы",
506 |         "questions": [
507 |             {
508 |                 "question": "Что такое идемпотентность операции?",
509 |                 "options": [
510 |                     (
511 |                         "Свойство давать одинаковый результат "
512 |                         "при повторном выполнении"
513 |                     ),
514 |                     "Способность к параллельному выполнению",
515 |                     "Атомарность транзакции",
516 |                     "Возможность отмены операции",
517 |                 ],
518 |                 "correct": 0,
519 |                 "explanation": "Повторный вызов не меняет результат.",
520 |             },
521 |             {
522 |                 "question": (
523 |                     "Какая сортировка в среднем имеет сложность O(n log n)?"
524 |                 ),
525 |                 "options": [
526 |                     "Пузырьковая сортировка",
527 |                     "Сортировка вставками",
528 |                     "Быстрая сортировка",
529 |                     "Сортировка выбором",
530 |                 ],
531 |                 "correct": 2,
532 |                 "explanation": "Быстрая сортировка в среднем — O(n log n).",
533 |             },
534 |             {
535 |                 "question": "Что такое нормализация базы данных?",
536 |                 "options": [
537 |                     "Организация данных для устранения избыточности",
538 |                     "Сжатие файлов БД",
539 |                     "Шифрование данных",
540 |                     "Резервное копирование",
541 |                 ],
542 |                 "correct": 0,
543 |                 "explanation": (
544 |                     "Нормализация снижает избыточность и аномалии."
545 |                 ),
546 |             },
547 |             {
548 |                 "question": "Что гласит CAP-теорема?",
549 |                 "options": [
550 |                     (
551 |                         "Из трёх свойств (согласованность, доступность, "
552 |                         "устойчивость к разделению) можно гарантировать "
553 |                         "не более двух"
554 |                     ),
555 |                     "Любую задачу можно решить за полиномиальное время",
556 |                     "Сложность алгоритма растёт экспоненциально",
557 |                     "Кэш всегда быстрее диска",
558 |                 ],
559 |                 "correct": 0,
560 |                 "explanation": "CAP-теорема Брюэра.",
561 |             },
562 |             {
563 |                 "question": (
564 |                     "Какой протокол обеспечивает шифрование трафика HTTP?"
565 |                 ),
566 |                 "options": ["FTP", "TLS", "SMTP", "UDP"],
567 |                 "correct": 1,
568 |                 "explanation": "HTTPS использует TLS.",
569 |             },
570 |         ],
571 |     },
572 | ]
573 | 
574 | 
575 | # --- Служебные функции -------------------------------------------------------
576 | 
577 | def _clear_quizzes() -> None:
578 |     """Удаляет все викторины и вопросы (каскадно)."""
579 |     conn = models.get_connection()
580 |     try:
581 |         conn.execute("DELETE FROM questions")
582 |         conn.execute("DELETE FROM quizzes")
583 |         conn.commit()
584 |     finally:
585 |         conn.close()
586 | 
587 | 
588 | def _existing_titles() -> set[str]:
589 |     """Множество названий уже существующих викторин."""
590 |     return {quiz["title"] for quiz in models.get_quizzes()}
591 | 
592 | 
593 | def export_json() -> Path:
594 |     """Выгружает тестовые данные в отдельный JSON-файл."""
595 |     grouped: dict[str, list[dict]] = {}
596 |     for quiz in SEED_QUIZZES:
597 |         grouped.setdefault(quiz["topic"], []).append(quiz)
598 | 
599 |     payload = {
600 |         "description": "Тестовые данные MVP Quiz Factory",
601 |         "topics": [
602 |             {
603 |                 "topic": topic,
604 |                 "quizzes": [
605 |                     {
606 |                         "difficulty": quiz["difficulty"],
607 |                         "title": quiz["title"],
608 |                         "questions": quiz["questions"],
609 |                     }
610 |                     for quiz in quizzes
611 |                 ],
612 |             }
613 |             for topic, quizzes in grouped.items()
614 |         ],
615 |     }
616 | 
617 |     JSON_PATH.write_text(
618 |         json.dumps(payload, ensure_ascii=False, indent=2),
619 |         encoding="utf-8",
620 |     )
621 |     return JSON_PATH
622 | 
623 | 
624 | def seed(reset: bool = False) -> dict:
625 |     """Заливает тестовые данные в БД и выгружает JSON.
626 | 
627 |     Возвращает сводку: сколько викторин создано/пропущено и их id.
628 |     """
629 |     models.init_db()
630 | 
631 |     if reset:
632 |         _clear_quizzes()
633 | 
634 |     existing = _existing_titles()
635 |     created_ids: list[int] = []
636 |     skipped = 0
637 | 
638 |     for quiz in SEED_QUIZZES:
639 |         if quiz["title"] in existing:
640 |             skipped += 1
641 |             continue
642 |         quiz_id = models.create_quiz(
643 |             topic=quiz["topic"],
644 |             difficulty=quiz["difficulty"],
645 |             title=quiz["title"],
646 |             questions=quiz["questions"],
647 |             created_by="seed",
648 |         )
649 |         created_ids.append(quiz_id)
650 | 
651 |     export_json()
652 | 
653 |     return {
654 |         "created": len(created_ids),
655 |         "skipped": skipped,
656 |         "ids": created_ids,
657 |         "total_quizzes": len(SEED_QUIZZES),
658 |         "total_questions": sum(
659 |             len(q["questions"]) for q in SEED_QUIZZES
660 |         ),
661 |         "json_path": str(JSON_PATH),
662 |         "db_path": models.DB_PATH,
663 |     }
664 | 
665 | 
666 | def main() -> None:
667 |     """Точка входа CLI."""
668 |     parser = argparse.ArgumentParser(
669 |         description="Заполняет БД Quiz Factory тестовыми данными."
670 |     )
671 |     parser.add_argument(
672 |         "--reset",
673 |         action="store_true",
674 |         help="очистить существующие викторины перед заливкой",
675 |     )
676 |     args = parser.parse_args()
677 | 
678 |     summary = seed(reset=args.reset)
679 | 
680 |     print("Тестовые данные залиты.")
681 |     print(f"  База данных : {summary['db_path']}")
682 |     print(f"  JSON-файл   : {summary['json_path']}")
683 |     print(
684 |         f"  Создано     : {summary['created']} "
685 |         f"из {summary['total_quizzes']}"
686 |     )
687 |     print(f"  Пропущено   : {summary['skipped']}")
688 |     print(f"  Вопросов    : {summary['total_questions']}")
689 |     print(f"  ID викторин : {summary['ids']}")
690 | 
691 | 
692 | if __name__ == "__main__":
693 |     main()
694 | 
<environment_details>
# VSCode Visible Files
backend\main.py

# VSCode Open Tabs
frontend/src/App.jsx,backend/main.py

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T17:28:54.311Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
The user wants me to split `main.py` into separate files:
- API routes (routers) into separate files
- Functions from models.py into separate files
- Pydantic classes into separate file

Let me plan the structure. This is a FastAPI app. Standard structure:

```
backend/
├── main.py              # app creation, middleware, include routers
├── schemas.py           # Pydantic classes
├── routers/
│   ├── __init__.py
│   ├── quizzes.py       # /api/quizzes routes
│   ├── level.py         # /api/level, /api/reset
│   ├── admin.py         # /api/admin/generate
│   └── health.py        # /api/health (maybe)
├── models/
│   ├── __init__.py
│   ├── database.py      # connection, init_db
│   ├── level.py         # level functions
│   └── quizzes.py       # quiz functions
```

Wait, but `models.py` is currently a module and imported as `import models`. If I convert it to a package `models/`, then `import models` still works and `models.get_level` etc. still work if `__init__.py` re-exports them. Also `seed_data.py` uses `models.get_connection`, `models.get_quizzes`, `models.create_quiz`, `models.init_db`, `models.DB_PATH`. So I should keep those accessible.

Let me think about a clean approach that keeps backwards compatibility.

Actually the request: "Api маршруты, функции из models.py, Pydantic классы в отдельные файлы." = "API routes, functions from models.py, Pydantic classes into separate files."

So split into:
1. API routes → separate files (routers)
2. Functions from models.py → separate files
3. Pydantic classes → separate file (schemas)

Let me design:

**backend/schemas.py** — Pydantic classes (AnswerItem, SubmitRequest, GenerateRequest).

**backend/routers/** package:
- `__init__.py`
- `health.py` — /api/health
- `quizzes.py` — /api/quizzes, /api/quizzes/{id}, /api/quizzes/{id}/submit
- `level.py` — /api/level, /api/reset
- `admin.py` — /api/admin/generate

But the routers need config (ADMIN_MODE, CORS_ORIGIN, USER_ID). Currently these are module-level in main.py. To avoid circular imports, I could create a `config.py` module. Actually the request says split routes, models functions, and pydantic classes. Config could go into a config module or stay in main. Let me create `config.py` to hold env-based settings to avoid circular imports (routers import config; main imports routers).

Hmm, but that's an extra file not explicitly requested. It's reasonable though — needed to avoid circular dependency. Actually, the sorting logic constants (DIFFICULTY_ORDER, SORT_*) could go into the quizzes router or a service module.

Let me think about adaptation logic `_compute_new_level` and `_adaptation_reason`. These are currently in main.py. They could go to a `services/adaptation.py` or into `routers/quizzes.py`. Since the task mentions separating things, maybe put adaptation into models or a separate service. Hmm. The task says "functions from models.py" into separate files. The adaptation functions are in main.py not models.py. I'll keep them within the quizzes router or a small `adaptation.py` service. Let me keep them in a service module to keep routes thin. Actually to keep it focused, I'll put adaptation helpers in `services/adaptation.py`? That adds complexity. 

Let me re-read: "Api маршруты, функции из models.py, Pydantic классы в отдельные файлы." The main goal is modularization. I'll do a clean structure:

```
backend/
├── main.py                 # app, CORS, lifespan, include_router
├── config.py               # env settings (ADMIN_MODE, CORS_ORIGIN, USER_ID)
├── schemas.py              # Pydantic models
├── routers/
│   ├── __init__.py
│   ├── health.py
│   ├── quizzes.py
│   ├── level.py
│   └── admin.py
├── models/                 # package
│   ├── __init__.py         # re-exports for backward compat
│   ├── db.py               # connection, init_db, constants, _now
│   ├── level.py            # level & adaptation log functions
│   └── quizzes.py          # quiz/question functions
├── ai_service.py
├── seed_data.py
```

For models package `__init__.py`, re-export everything so `import models; models.get_level(...)` works, and `from models import get_connection` works too. Also `models.DB_PATH`, `models.DEFAULT_USER_ID`, `models.MIN_LEVEL`, `models.MAX_LEVEL` needed.

For routers, use `APIRouter`. Sorting logic needs DIFFICULTY_ORDER, SORT_* constants — put them in `routers/quizzes.py` or a shared module. Keep in quizzes.py.

Adaptation helper functions `_compute_new_level`, `_adaptation_reason` — put them in `models/level.py`? They're domain logic. Hmm, they operate on level. Actually let me put them in a `services/adaptation.py`. Hmm, or in `models/level.py` as part of level domain. But models is data access layer. I think a `services/` layer is cleaner. But the task explicitly only mentions 3 things. Let me keep it simpler: put adaptation logic in `routers/quizzes.py` since it's only used there. That keeps route file cohesive.

Actually wait — putting business logic in the router is fine for this small app. But a cleaner separation... I'll put adaptation helpers into a small `adaptation.py` module at backend root? Let me not over-engineer. I'll keep them in the quizzes router.

Hmm, but there's a subtlety: the sort logic. Let me keep constants and logic in the router.

Now config.py: needs `load_dotenv()` then read env. Let me create config.py with:
```python
import os
from dotenv import load_dotenv
import models

load_dotenv()

CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")
ADMIN_MODE = os.getenv("ADMIN_MODE", "false").strip().lower() == "true"
USER_ID = models.DEFAULT_USER_ID
```

Wait but importing models in config, and models importing config? models doesn't import config. Good. main imports config and routers. routers import config. No cycle.

Actually, does config need models? USER_ID = models.DEFAULT_USER_ID = 1. I could just hardcode via a constant, but better import. models package __init__ imports db/level/quizzes which import dotenv etc. Fine.

Now let me write the files.

Let me start with schemas.py.

```python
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
```

Now models package. Split into db.py, level.py, quizzes.py, __init__.py.

**models/db.py**:
```python
"""Базовый слой доступа к SQLite: подключение и инициализация схемы."""

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

DEFAULT_USER_ID = 1
DEFAULT_LEVEL = 3
MIN_LEVEL = 1
MAX_LEVEL = 5

_BASE_DIR = Path(__file__).resolve().parent.parent
_db_path_env = os.getenv("DB_PATH", "quiz.db")
if os.path.isabs(_db_path_env):
    DB_PATH = _db_path_env
else:
    DB_PATH = str(_BASE_DIR / _db_path_env)


def _now() -> str:
    ...


def get_connection() -> sqlite3.Connection:
    ...


def init_db() -> None:
    ...
```

Note: `_BASE_DIR = Path(__file__).resolve().parent` was backend/ when models.py was in backend/. Now file is backend/models/db.py, so parent is backend/models, parent.parent is backend. So `_BASE_DIR = Path(__file__).resolve().parent.parent`. Good.

**models/level.py**: get_level, set_level, level_to_difficulty, log_adaptation, get_adaptation_log, reset. Imports from .db.

**models/quizzes.py**: create_quiz, get_quizzes, get_quiz, get_questions, save_result. Imports from .db.

**models/__init__.py**: re-export.

```python
"""Слой доступа к данным Quiz Factory.

Пакет собран из подмодулей: базовое подключение (``db``), работа с уровнем
пользователя (``level``) и викторинами (``quizzes``). Имена реэкспортируются
здесь, поэтому прежний импорт ``import models`` продолжает работать.
"""

from .db import (
    DB_PATH,
    DEFAULT_LEVEL,
    DEFAULT_USER_ID,
    MAX_LEVEL,
    MIN_LEVEL,
    get_connection,
    init_db,
)
from .level import (
    get_adaptation_log,
    get_level,
    level_to_difficulty,
    log_adaptation,
    reset,
    set_level,
)
from .quizzes import (
    create_quiz,
    get_quiz,
    get_questions,
    get_quizzes,
    save_result,
)

__all__ = [
    "DB_PATH",
    "DEFAULT_LEVEL",
    "DEFAULT_USER_ID",
    "MAX_LEVEL",
    "MIN_LEVEL",
    "get_connection",
    "init_db",
    "get_adaptation_log",
    "get_level",
    "level_to_difficulty",
    "log_adaptation",
    "reset",
    "set_level",
    "create_quiz",
    "get_quiz",
    "get_questions",
    "get_quizzes",
    "save_result",
]
```

Wait — `_now` is used by level.py and quizzes.py. They import it from .db. Fine (it's private but within package).

Now routers.

**routers/__init__.py** — empty or docstring.

**routers/health.py**:
```python
"""Служебные роуты."""

from fastapi import APIRouter

from config import ADMIN_MODE

router = APIRouter(tags=["service"])


@router.get("/api/health")
def health() -> dict:
    """Проверка доступности сервиса."""
    return {"status": "ok", "admin_mode": ADMIN_MODE}
```

**routers/quizzes.py**: the list_quizzes, get_quiz, submit_quiz. Needs config.USER_ID, models, schemas, adaptation helpers.

**routers/level.py**: get_level, reset.

**routers/admin.py**: admin_generate.

Then main.py:
```python
"""Quiz Factory — FastAPI-приложение.
...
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
```

Now, `config.py` imports models. `routers/quizzes.py` imports config. main imports routers. But wait: does anything import config before models package fully loaded? config imports models (package) — fine.

Potential circular: models doesn't import config. routers import config and models and schemas. No cycles.

Now, let me handle the adaptation helpers. I'll put them in `routers/quizzes.py` as module-level private functions. Actually, maybe better in a `services/adaptation.py`. But let's keep minimal and put in quizzes router. Hmm, but they logically belong to domain. I'll create `adaptation.py`? The task says functions from models.py into separate files — adaptation functions aren't from models.py. I'll keep them in the quizzes router to limit scope.

Actually, let me reconsider: a cleaner approach that keeps routers thin is to put adaptation in models/level.py as domain helpers. But that mixes data access with business logic. Given small scope, I'll create `services.py`? Hmm.

Let me just put them in `routers/quizzes.py`. Simple.

Now, DIFFICULTY_ORDER and SORT_* constants go into `routers/quizzes.py`.

Let me now write everything. I'll create files then update main.py.

Let me create:
1. backend/schemas.py (new)
2. backend/config.py (new)
3. backend/models/db.py (new)
4. backend/models/level.py (new)
5. backend/models/quizzes.py (new)
6. backend/models/__init__.py (new)
7. backend/routers/__init__.py (new)
8. backend/routers/health.py (new)
9. backend/routers/quizzes.py (new)
10. backend/routers/level.py (new)
11. backend/routers/admin.py (new)
12. Update backend/main.py
13. Delete backend/models.py (old) — need to remove because now it's a package `models/`. Can't have both `models.py` and `models/` — actually Python: if both exist, the package (directory) takes precedence? Actually regular package (with __init__.py) vs module — the package wins? Let me recall: The finder checks for packages first? Actually importlib FileFinder checks directories first (package) then files. So package takes precedence. But it's confusing; better to delete models.py. I'll delete it via command.

Let me create the files. I need to be careful about the existing running uvicorn — it will auto-reload? The command was `python -m uvicorn main:app --host 127.0.0.1 --port 8000` without --reload. So it won't reload. That's fine; user can restart.

Let me now create the files.

Let me write models/db.py carefully, preserving content.

For the `_now` import in level/quizzes: `from .db import _now, get_connection, ...`.

Now writing.

Let me create all files. I'll do multiple write_to_file calls. But the instructions say wait for confirmation after each tool use... Actually "For example, if asked to make a todo app, you would create a file, wait for the user's response it was created successfully, then create another file". Hmm, but also "you may use multiple tools in a single message when appropriate". For file creation, it's safer to create one at a time? But that's a lot of round trips. The guidance says each tool use should be informed by previous. However creating independent new files can be done in parallel. I'll batch a few new files in one message since they're independent.

Actually the tool results come back and I need to confirm. Let me batch the new files creation. I'll create them in one message with multiple write_to_file calls. Then update main.py and delete old models.py.

Let me start.

Let me create a todo list first since this is multi-step. The environment says "You have not created a todo list yet. Create one with update_todo_list if your task is complicated." This is moderately complex. I'll create a todo list.

Let me create todo list and then the files. Actually I can only call update_todo_list alone? No, it can be combined. But new_task must be alone. update_todo_list can be combined with others? To be safe, I'll call update_todo_list in the same message as the file writes. Hmm, but results ordering. Let me just do update_todo_list first alone, then proceed. Actually let me combine to save round trips — but the rules about waiting... Let me do todo list separately then files.

I'll do update_todo_list alone first.

Actually, let me just combine update_todo_list with the file creations in a single message. The tool spec doesn't forbid it. But to be safe and clear, I'll send update_todo_list and the new-file writes together. Hmm, risk: if update fails? Unlikely.

Let me be pragmatic: send todo list + all new file writes in one message.

Wait, there's a subtlety: config.py imports models, and I'm creating models package in same batch. That's fine since it's just files.

Let me write.

models/db.py content:

```python
"""Базовый слой доступа к данным Quiz Factory.

Стандартный модуль ``sqlite3`` без ORM. Здесь живут константы уровня,
подключение к БД и создание схемы.
"""

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

# Загружаем переменные окружения из backend/.env (если файл есть).
load_dotenv()

# --- Константы ---------------------------------------------------------------

# Единственный пользователь приложения.
DEFAULT_USER_ID = 1

# Стартовый и границы уровня.
DEFAULT_LEVEL = 3
MIN_LEVEL = 1
MAX_LEVEL = 5

# Абсолютный путь к БД: относительный DB_PATH считается от папки backend/.
_BASE_DIR = Path(__file__).resolve().parent.parent
_db_path_env = os.getenv("DB_PATH", "quiz.db")
if os.path.isabs(_db_path_env):
    DB_PATH = _db_path_env
else:
    DB_PATH = str(_BASE_DIR / _db_path_env)


# --- Служебные функции -------------------------------------------------------

def _now() -> str:
    """Текущее время в ISO 8601 (UTC)."""
    return datetime.now(timezone.utc).isoformat()


def get_connection() -> sqlite3.Connection:
    ...


def init_db() -> None:
    ...
```

Good.

Now let me produce all content precisely.

I'll now write. Let me create the todo list and files.

Actually, I realize I should double check: is there `backend/__init__.py`? The backend is run as `python -m uvicorn main:app` from backend dir, so `main` is a top-level module and `import models`, `import config`, `from routers import ...` work as top-level. Good. `routers` is a package with __init__.py, `models` is a package.

Let me write the files now.

I'll batch: update_todo_list + schemas.py + config.py + models/db.py + models/level.py + models/quizzes.py + models/__init__.py + routers/__init__.py + routers/health.py + routers/quizzes.py + routers/level.py + routers/admin.py. That's a lot in one message but they're independent. Then next message: update main.py + delete models.py.

Hmm, mixing update_todo_list with write_to_file — allowed I think. Let me do it.

Actually, to reduce risk of one failing, I'll just do the writes and the todo. Fine.

Let me write content for routers/quizzes.py:

```python
"""Роуты каталога викторин: список, получение и прохождение."""

from fastapi import APIRouter, HTTPException

import models
from config import USER_ID
from schemas import SubmitRequest

router = APIRouter(tags=["quizzes"])

# Порядок сложностей для сортировки каталога (от лёгких к сложным).
DIFFICULTY_ORDER = {"easy": 0, "medium": 1, "hard": 2}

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


@router.get("/api/quizzes")
def list_quizzes(...):
    ...


@router.get("/api/quizzes/{quiz_id}")
def get_quiz(quiz_id: int) -> dict:
    ...


@router.post("/api/quizzes/{quiz_id}/submit")
def submit_quiz(quiz_id: int, payload: SubmitRequest) -> dict:
    ...
```

Good.

routers/level.py:
```python
"""Роуты уровня пользователя и сброса."""

from fastapi import APIRouter

import models
from config import USER_ID

router = APIRouter(tags=["level"])


@router.get("/api/level")
def get_level() -> dict:
    ...


@router.post("/api/reset")
def reset() -> dict:
    ...
```

routers/admin.py:
```python
"""Роут генерации викторин (только при ADMIN_MODE=true)."""

from fastapi import APIRouter, HTTPException

import ai_service
import models
from config import ADMIN_MODE
from schemas import GenerateRequest

router = APIRouter(tags=["admin"])


@router.post("/api/admin/generate")
def admin_generate(payload: GenerateRequest) -> dict:
    ...
```

Now let me write all.

Let me be careful with the exact original docstrings and code for the moved route functions to preserve behavior.

Now proceed.
Проанализировал структуру. Разобью [`backend/main.py`](backend/main.py:1) и [`backend/models.py`](backend/models.py:1) на модули: Pydantic-схемы → `schemas.py`, роуты → пакет `routers/`, функции доступа к данным → пакет `models/` с реэкспортом (чтобы сохранить совместимость с [`backend/seed_data.py`](backend/seed_data.py:15)).


[Tool Use: update_todo_list]
Todos: [-] Создать schemas.py с Pydantic-классами
[ ] Создать config.py с настройками окружения
[ ] Разбить models.py на пакет models/ (db, level, quizzes, __init__)
[ ] Вынести API-роуты в пакет routers/ (health, quizzes, level, admin)
[ ] Переписать main.py: только создание app, CORS, подключение роутеров
[ ] Удалить старый models.py
[ ] Проверить импорты/запуск
[Tool Use: write_to_file]
Path: backend/schemas.py
Content: """Pydantic-схемы запросов Quiz Factory."""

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

[Tool Use: write_to_file]
Path: backend/config.py
Content: """Настройки приложения, читаемые из переменных окружения (.env).

Вынесено отдельно, чтобы роуты и точка входа не зависели друг от друга
напрямую (иначе возник бы циклический импорт).
"""

import os

from dotenv import load_dotenv

import models

load_dotenv()

# Разрешённый источник для CORS.
CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")

# Режим администратора: включает эндпоинт генерации викторин.
ADMIN_MODE = os.getenv("ADMIN_MODE", "false").strip().lower() == "true"

# Единственный пользователь приложения (без аутентификации).
USER_ID = models.DEFAULT_USER_ID

[Tool Use: write_to_file]
Path: backend/models/db.py
Content: """Базовый слой доступа к данным Quiz Factory.

Используется стандартный модуль ``sqlite3`` без ORM. Здесь живут константы
уровня, подключение к БД и создание схемы.
"""

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

# Загружаем переменные окружения из backend/.env (если файл есть).
load_dotenv()

# --- Константы ---------------------------------------------------------------

# Единственный пользователь приложения.
DEFAULT_USER_ID = 1

# Стартовый и границы уровня.
DEFAULT_LEVEL = 3
MIN_LEVEL = 1
MAX_LEVEL = 5

# Абсолютный путь к БД: относительный DB_PATH считается от папки backend/.
_BASE_DIR = Path(__file__).resolve().parent.parent
_db_path_env = os.getenv("DB_PATH", "quiz.db")
if os.path.isabs(_db_path_env):
    DB_PATH = _db_path_env
else:
    DB_PATH = str(_BASE_DIR / _db_path_env)


# --- Служебные функции -------------------------------------------------------

def _now() -> str:
    """Текущее время в ISO 8601 (UTC)."""
    return datetime.now(timezone.utc).isoformat()


def get_connection() -> sqlite3.Connection:
    """Новое соединение с БД (по одному на вызов — безопасно в потоках)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    """Создаёт таблицы и гарантирует наличие записи уровня пользователя."""
    conn = get_connection()
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS quizzes (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                topic       TEXT    NOT NULL,
                difficulty  TEXT    NOT NULL,
                title       TEXT    NOT NULL,
                created_by  TEXT    NOT NULL DEFAULT 'admin',
                created_at  TEXT    NOT NULL
            );

            CREATE TABLE IF NOT EXISTS questions (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_id     INTEGER NOT NULL,
                question    TEXT    NOT NULL,
                options     TEXT    NOT NULL,   -- JSON-массив вариантов
                correct     INTEGER NOT NULL,   -- индекс правильного варианта
                explanation TEXT,
                FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS quiz_results (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_id    INTEGER NOT NULL,
                user_id    INTEGER NOT NULL,
                total      INTEGER NOT NULL,
                correct    INTEGER NOT NULL,
                created_at TEXT    NOT NULL,
                FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS user_level (
                user_id    INTEGER PRIMARY KEY,
                level      INTEGER NOT NULL,
                updated_at TEXT    NOT NULL
            );

            CREATE TABLE IF NOT EXISTS adaptation_log (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id    INTEGER NOT NULL,
                quiz_id    INTEGER,
                old_level  INTEGER NOT NULL,
                new_level  INTEGER NOT NULL,
                reason     TEXT    NOT NULL,
                created_at TEXT    NOT NULL
            );
            """
        )
        conn.execute(
            "INSERT OR IGNORE INTO user_level (user_id, level, updated_at) "
            "VALUES (?, ?, ?)",
            (DEFAULT_USER_ID, DEFAULT_LEVEL, _now()),
        )
        conn.commit()
    finally:
        conn.close()

[Tool Use: write_to_file]
Path: backend/models/level.py
Content: """Работа с уровнем пользователя и журналом адаптации."""

from .db import (
    DEFAULT_LEVEL,
    DEFAULT_USER_ID,
    MAX_LEVEL,
    MIN_LEVEL,
    _now,
    get_connection,
)


def get_level(user_id: int = DEFAULT_USER_ID) -> int:
    """Возвращает текущий уровень пользователя (по умолчанию 3)."""
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT level FROM user_level WHERE user_id = ?", (user_id,)
        ).fetchone()
        return row["level"] if row else DEFAULT_LEVEL
    finally:
        conn.close()


def set_level(user_id: int, level: int) -> None:
    """Устанавливает уровень пользователя с ограничением 1..5."""
    level = max(MIN_LEVEL, min(MAX_LEVEL, int(level)))
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO user_level (user_id, level, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                level = excluded.level,
                updated_at = excluded.updated_at
            """,
            (user_id, level, _now()),
        )
        conn.commit()
    finally:
        conn.close()


def level_to_difficulty(level: int) -> str:
    """Сопоставляет уровень пользователя и сложность викторины."""
    if level <= 2:
        return "easy"
    if level == 3:
        return "medium"
    return "hard"


def log_adaptation(
    user_id: int,
    quiz_id: int | None,
    old_level: int,
    new_level: int,
    reason: str,
) -> None:
    """Пишет запись в журнал адаптации."""
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO adaptation_log
                (user_id, quiz_id, old_level, new_level, reason, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (user_id, quiz_id, old_level, new_level, reason, _now()),
        )
        conn.commit()
    finally:
        conn.close()


def get_adaptation_log(
    user_id: int = DEFAULT_USER_ID, limit: int = 5
) -> list[dict]:
    """Последние ``limit`` записей журнала адаптации (сначала новые)."""
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT id, user_id, quiz_id, old_level, new_level,
                   reason, created_at
            FROM adaptation_log
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (user_id, limit),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def reset(user_id: int = DEFAULT_USER_ID) -> int:
    """Сбрасывает уровень к 3 и очищает журнал адаптации."""
    conn = get_connection()
    try:
        conn.execute(
            "DELETE FROM adaptation_log WHERE user_id = ?", (user_id,)
        )
        conn.execute(
            "INSERT INTO user_level (user_id, level, updated_at) "
            "VALUES (?, ?, ?) "
            "ON CONFLICT(user_id) DO UPDATE SET "
            "level = excluded.level, updated_at = excluded.updated_at",
            (user_id, DEFAULT_LEVEL, _now()),
        )
        conn.commit()
        return DEFAULT_LEVEL
    finally:
        conn.close()

[Tool Use: write_to_file]
Path: backend/models/quizzes.py
Content: """Работа с викторинами, вопросами и результатами прохождения."""

import json

from .db import _now, get_connection


def create_quiz(
    topic: str,
    difficulty: str,
    title: str,
    questions: list[dict],
    created_by: str = "admin",
) -> int:
    """Создаёт викторину с вопросами и возвращает её id.

    ``questions`` — список словарей вида
    ``{"question": str, "options": list[str], "correct": int,
    "explanation": str}``.
    """
    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            INSERT INTO quizzes
                (topic, difficulty, title, created_by, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (topic, difficulty, title, created_by, _now()),
        )
        quiz_id = cursor.lastrowid or 0
        for q in questions:
            conn.execute(
                """
                INSERT INTO questions
                    (quiz_id, question, options, correct, explanation)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    quiz_id,
                    q["question"],
                    json.dumps(q["options"], ensure_ascii=False),
                    int(q["correct"]),
                    q.get("explanation", ""),
                ),
            )
        conn.commit()
        return quiz_id
    finally:
        conn.close()


def get_quizzes() -> list[dict]:
    """Все викторины с количеством вопросов и числом прохождений.

    ``plays`` — количество записей в ``quiz_results`` для викторины, т.е.
    мера популярности. ``COUNT(DISTINCT ...)`` защищает от дублирования
    строк из-за двух LEFT JOIN.
    """
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT q.id, q.topic, q.difficulty, q.title, q.created_by,
                   q.created_at,
                   COUNT(DISTINCT qu.id) AS question_count,
                   COUNT(DISTINCT r.id)  AS plays
            FROM quizzes q
            LEFT JOIN questions qu ON qu.quiz_id = q.id
            LEFT JOIN quiz_results r ON r.quiz_id = q.id
            GROUP BY q.id
            ORDER BY q.created_at DESC, q.id DESC
            """
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def get_quiz(quiz_id: int) -> dict | None:
    """Метаданные викторины по id или ``None``."""
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT id, topic, difficulty, title, created_by, created_at "
            "FROM quizzes WHERE id = ?",
            (quiz_id,),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_questions(quiz_id: int, include_answers: bool = False) -> list[dict]:
    """Вопросы викторины.

    При ``include_answers=False`` правильные ответы и пояснения не отдаются
    (для клиента); при ``True`` возвращаются полностью (для проверки).
    """
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT id, question, options, correct, explanation "
            "FROM questions WHERE quiz_id = ? ORDER BY id",
            (quiz_id,),
        ).fetchall()
    finally:
        conn.close()

    result: list[dict] = []
    for row in rows:
        item = {
            "id": row["id"],
            "question": row["question"],
            "options": json.loads(row["options"]),
        }
        if include_answers:
            item["correct"] = row["correct"]
            item["explanation"] = row["explanation"]
        result.append(item)
    return result


def save_result(quiz_id: int, user_id: int, total: int, correct: int) -> int:
    """Сохраняет результат прохождения, возвращает id записи."""
    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            INSERT INTO quiz_results
                (quiz_id, user_id, total, correct, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (quiz_id, user_id, total, correct, _now()),
        )
        conn.commit()
        return cursor.lastrowid or 0
    finally:
        conn.close()

[Tool Use: write_to_file]
Path: backend/models/__init__.py
Content: """Слой доступа к данным Quiz Factory.

Пакет собран из подмодулей: базовое подключение и схема (``db``), работа с
уровнем пользователя (``level``) и викторинами (``quizzes``). Публичные имена
реэкспортируются здесь, поэтому прежний импорт ``import models`` продолжает
работать без изменений.
"""

from .db import (
    DB_PATH,
    DEFAULT_LEVEL,
    DEFAULT_USER_ID,
    MAX_LEVEL,
    MIN_LEVEL,
    get_connection,
    init_db,
)
from .level import (
    get_adaptation_log,
    get_level,
    level_to_difficulty,
    log_adaptation,
    reset,
    set_level,
)
from .quizzes import (
    create_quiz,
    get_quiz,
    get_questions,
    get_quizzes,
    save_result,
)

__all__ = [
    "DB_PATH",
    "DEFAULT_LEVEL",
    "DEFAULT_USER_ID",
    "MAX_LEVEL",
    "MIN_LEVEL",
    "get_connection",
    "init_db",
    "get_adaptation_log",
    "get_level",
    "level_to_difficulty",
    "log_adaptation",
    "reset",
    "set_level",
    "create_quiz",
    "get_quiz",
    "get_questions",
    "get_quizzes",
    "save_result",
]

[Tool Use: write_to_file]
Path: backend/routers/__init__.py
Content: """Пакет API-роутов Quiz Factory.

Каждый модуль экспортирует ``router`` (``fastapi.APIRouter``), который
подключается в ``main.py``.
"""

[Tool Use: write_to_file]
Path: backend/routers/health.py
Content: """Служебный роут проверки доступности сервиса."""

from fastapi import APIRouter

from config import ADMIN_MODE

router = APIRouter(tags=["service"])


@router.get("/api/health")
def health() -> dict:
    """Проверка доступности сервиса."""
    return {"status": "ok", "admin_mode": ADMIN_MODE}

[Tool Use: write_to_file]
Path: backend/routers/quizzes.py
Content: """Роуты каталога викторин: список, получение и прохождение."""

from fastapi import APIRouter, HTTPException

import models
from config import USER_ID
from schemas import SubmitRequest

router = APIRouter(tags=["quizzes"])

# Порядок сложностей для сортировки каталога (от лёгких к сложным).
DIFFICULTY_ORDER = {"easy": 0, "medium": 1, "hard": 2}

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


@router.get("/api/quizzes")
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
        "created_at": quiz["created_at"],
        "questions": questions,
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

[Tool Use: write_to_file]
Path: backend/routers/level.py
Content: """Роуты уровня пользователя и сброса адаптации."""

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

[Tool Use: write_to_file]
Path: backend/routers/admin.py
Content: """Админский роут генерации викторин через AI."""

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
    )

    return {
        "id": quiz_id,
        "topic": result["topic"],
        "difficulty": result["difficulty"],
        "title": result["title"],
        "count": len(questions),
        "source": result["source"],
    }


---

**User:**

[Tool]
Todo list updated successfully.
[Tool]
{"path":"backend/schemas.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
{"path":"backend/config.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
{"path":"backend/models/db.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
{"path":"backend/models/level.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline.","problems":"\n\nNew problems detected after saving the file:\nbackend/models/level.py\n- [Mypy Error] 3 | from .db import ( : Cannot find implementation or library stub for module named \".db\""}
[Tool]
{"path":"backend/models/quizzes.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline.","problems":"\n\nNew problems detected after saving the file:\nbackend/models/quizzes.py\n- [Mypy Error] 5 | from .db import _now, get_connection : Cannot find implementation or library stub for module named \".db\""}
[Tool]
{"path":"backend/models/__init__.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
{"path":"backend/routers/__init__.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
{"path":"backend/routers/health.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
{"path":"backend/routers/quizzes.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
{"path":"backend/routers/level.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
{"path":"backend/routers/admin.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
<environment_details>
# VSCode Visible Files
backend\routers\admin.py

# VSCode Open Tabs
frontend/src/App.jsx,backend/schemas.py,backend/config.py,backend/models/db.py,backend/models/level.py,backend/models/quizzes.py,backend/models/__init__.py,backend/routers/__init__.py,backend/routers/health.py,backend/routers/quizzes.py,backend/routers/level.py,backend/routers/admin.py

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T17:32:25.562Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать schemas.py с Pydantic-классами | In Progress |
| 2 | Создать config.py с настройками окружения | Pending |
| 3 | Разбить models.py на пакет models/ (db, level, quizzes, __init__) | Pending |
| 4 | Вынести API-роуты в пакет routers/ (health, quizzes, level, admin) | Pending |
| 5 | Переписать main.py: только создание app, CORS, подключение роутеров | Pending |
| 6 | Удалить старый models.py | Pending |
| 7 | Проверить импорты/запуск | Pending |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
The mypy errors about ".db" are because models.py still exists (module shadows package) and mypy is confused. Once I delete models.py, it should resolve. Let me now rewrite main.py and delete models.py.

Let me rewrite main.py.
Файлы созданы. Ошибки mypy про `.db` вызваны тем, что старый `models.py` ещё существует и конфликтует с пакетом. Переписываю [`backend/main.py`](backend/main.py:1) и удаляю старый модуль.


[Tool Use: write_to_file]
Path: backend/main.py
Content: """Quiz Factory — FastAPI-приложение.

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

[Tool Use: execute_command]
Command: del models.py
Cwd: c:/Dev/quiz-factory/backend

---

**User:**

[Tool]
{"path":"backend/main.py","operation":"modified","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
[Tool]
Command executed in terminal within working directory 'c:/Dev/quiz-factory/backend'. Exit code: 0
Output:

<environment_details>
# VSCode Visible Files
backend\main.py

# VSCode Open Tabs
frontend/src/App.jsx,backend/schemas.py,backend/config.py,backend/models/db.py,backend/models/level.py,backend/models/quizzes.py,backend/models/__init__.py,backend/routers/__init__.py,backend/routers/health.py,backend/routers/quizzes.py,backend/routers/level.py,backend/routers/admin.py,backend/main.py

# Recently Modified Files
These files have been modified since you last accessed them (file was just edited so you may need to re-read it before editing):
backend/main.py

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T17:32:40.182Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать schemas.py с Pydantic-классами | In Progress |
| 2 | Создать config.py с настройками окружения | Pending |
| 3 | Разбить models.py на пакет models/ (db, level, quizzes, __init__) | Pending |
| 4 | Вынести API-роуты в пакет routers/ (health, quizzes, level, admin) | Pending |
| 5 | Переписать main.py: только создание app, CORS, подключение роутеров | Pending |
| 6 | Удалить старый models.py | Pending |
| 7 | Проверить импорты/запуск | Pending |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
Now let me verify by importing the app. Let me run a quick check to ensure imports work. I'll run python -c to import main and check routes.

Let me update the todo list and run verification.
Обновляю статус и проверяю, что приложение импортируется и роуты зарегистрированы.


[Tool Use: update_todo_list]
Todos: [x] Создать schemas.py с Pydantic-классами
[x] Создать config.py с настройками окружения
[x] Разбить models.py на пакет models/ (db, level, quizzes, __init__)
[x] Вынести API-роуты в пакет routers/ (health, quizzes, level, admin)
[x] Переписать main.py: только создание app, CORS, подключение роутеров
[x] Удалить старый models.py
[-] Проверить импорты/запуск
[Tool Use: execute_command]
Command: python -c "import main; print('OK'); print(sorted({r.path for r in main.app.routes}))"
Cwd: c:/Dev/quiz-factory/backend

---

**User:**

[Tool]
Todo list updated successfully.
[Tool]
Command executed in terminal within working directory 'c:/Dev/quiz-factory/backend'. Command execution was not successful, inspect the cause and adjust as needed.
Exit code: 1
Output:
Traceback (most recent call last):
OK
  File "<string>", line 1, in <module>
    import main; print('OK'); print(sorted({r.path for r in main.app.routes}))
                                            ^^^^^^
AttributeError: '_IncludedRouter' object has no attribute 'path'

<environment_details>
# VSCode Visible Files
backend\main.py

# VSCode Open Tabs
frontend/src/App.jsx,backend/schemas.py,backend/config.py,backend/models/db.py,backend/models/level.py,backend/models/quizzes.py,backend/models/__init__.py,backend/routers/__init__.py,backend/routers/health.py,backend/routers/quizzes.py,backend/routers/level.py,backend/routers/admin.py,backend/main.py

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T17:32:48.602Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать schemas.py с Pydantic-классами | Completed |
| 2 | Создать config.py с настройками окружения | Completed |
| 3 | Разбить models.py на пакет models/ (db, level, quizzes, __init__) | Completed |
| 4 | Вынести API-роуты в пакет routers/ (health, quizzes, level, admin) | Completed |
| 5 | Переписать main.py: только создание app, CORS, подключение роутеров | Completed |
| 6 | Удалить старый models.py | Completed |
| 7 | Проверить импорты/запуск | In Progress |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
The import succeeded ("OK" printed). The error was only in my introspection snippet because this FastAPI version uses `_IncludedRouter`. The import itself worked. Let me verify routes properly by filtering objects with `path` attribute.

Also I should verify models package works, e.g. import models and call functions. Let me run a better check.
Импорт прошёл (выведено `OK`); ошибка только в моём способе перечисления роутов — в этой версии FastAPI `include_router` создаёт объект без атрибута `path`. Проверю корректно и заодно доступность эндпоинтов через тест-клиент.




[Tool Use: execute_command]
Command: python -c "import main; print('routes:'); [print(' ', getattr(r,'path',r)) for r in main.app.routes]; import models; print('models OK', models.DB_PATH, models.get_level())"
Cwd: c:/Dev/quiz-factory/backend

---

**User:**

[Tool]
Command executed in terminal within working directory 'c:/Dev/quiz-factory/backend'. Exit code: 0
Output:
routes:
  /openapi.json
  /docs
  /docs/oauth2-redirect
  /redoc
  _IncludedRouter(original_router=<fastapi.routing.APIRouter object at 0x0000018988872850>, include_context=_RouterIncludeContext(included_router=<fastapi.routing.APIRouter object at 0x0000018988872850>, prefix='', tags=[], dependencies=[], default_response_class=<fastapi.datastructures.DefaultPlaceholder object at 0x000001898858D4A0>, responses={}, callbacks=[], deprecated=None, include_in_schema=True, generate_unique_id_function=<fastapi.datastructures.DefaultPlaceholder object at 0x000001898858D4F0>, strict_content_type=True, dependency_overrides_provider=<fastapi.applications.FastAPI object at 0x000001898883D7F0>, max_body_size=None, form_limits={}), _effective_candidates=[], _effective_candidates_version=None, _effective_low_priority_routes=[], _effective_low_priority_routes_version=None)
  _IncludedRouter(original_router=<fastapi.routing.APIRouter object at 0x00000189888B6060>, include_context=_RouterIncludeContext(included_router=<fastapi.routing.APIRouter object at 0x00000189888B6060>, prefix='', tags=[], dependencies=[], default_response_class=<fastapi.datastructures.DefaultPlaceholder object at 0x000001898858D4A0>, responses={}, callbacks=[], deprecated=None, include_in_schema=True, generate_unique_id_function=<fastapi.datastructures.DefaultPlaceholder object at 0x000001898858D4F0>, strict_content_type=True, dependency_overrides_provider=<fastapi.applications.FastAPI object at 0x000001898883D7F0>, max_body_size=None, form_limits={}), _effective_candidates=[], _effective_candidates_version=None, _effective_low_priority_routes=[], _effective_low_priority_routes_version=None)
  _IncludedRouter(original_router=<fastapi.routing.APIRouter object at 0x0000018988872710>, include_context=_RouterIncludeContext(included_router=<fastapi.routing.APIRouter object at 0x0000018988872710>, prefix='', tags=[], dependencies=[], default_response_class=<fastapi.datastructures.DefaultPlaceholder object at 0x000001898858D4A0>, responses={}, callbacks=[], deprecated=None, include_in_schema=True, generate_unique_id_function=<fastapi.datastructures.DefaultPlaceholder object at 0x000001898858D4F0>, strict_content_type=True, dependency_overrides_provider=<fastapi.applications.FastAPI object at 0x000001898883D7F0>, max_body_size=None, form_limits={}), _effective_candidates=[], _effective_candidates_version=None, _effective_low_priority_routes=[], _effective_low_priority_routes_version=None)
  _IncludedRouter(original_router=<fastapi.routing.APIRouter object at 0x00000189885352B0>, include_context=_RouterIncludeContext(included_router=<fastapi.routing.APIRouter object at 0x00000189885352B0>, prefix='', tags=[], dependencies=[], default_response_class=<fastapi.datastructures.DefaultPlaceholder object at 0x000001898858D4A0>, responses={}, callbacks=[], deprecated=None, include_in_schema=True, generate_unique_id_function=<fastapi.datastructures.DefaultPlaceholder object at 0x000001898858D4F0>, strict_content_type=True, dependency_overrides_provider=<fastapi.applications.FastAPI object at 0x000001898883D7F0>, max_body_size=None, form_limits={}), _effective_candidates=[], _effective_candidates_version=None, _effective_low_priority_routes=[], _effective_low_priority_routes_version=None)
models OK C:\Dev\quiz-factory\backend\quiz.db 3

<environment_details>
# VSCode Visible Files
backend\main.py

# VSCode Open Tabs
frontend/src/App.jsx,backend/schemas.py,backend/config.py,backend/models/db.py,backend/models/level.py,backend/models/quizzes.py,backend/models/__init__.py,backend/routers/__init__.py,backend/routers/health.py,backend/routers/quizzes.py,backend/routers/level.py,backend/routers/admin.py,backend/main.py

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T17:32:56.091Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать schemas.py с Pydantic-классами | Completed |
| 2 | Создать config.py с настройками окружения | Completed |
| 3 | Разбить models.py на пакет models/ (db, level, quizzes, __init__) | Completed |
| 4 | Вынести API-роуты в пакет routers/ (health, quizzes, level, admin) | Completed |
| 5 | Переписать main.py: только создание app, CORS, подключение роутеров | Completed |
| 6 | Удалить старый models.py | Completed |
| 7 | Проверить импорты/запуск | In Progress |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
The app imports fine and 4 routers are included. `models` package works: `models.DB_PATH`, `models.get_level()` = 3. 

Let me also verify with the TestClient that endpoints respond, to be thorough. Actually the running server is old code; but I can use TestClient to check. Let me do a quick TestClient run for /api/health, /api/quizzes, /api/level. Actually FastAPI TestClient requires httpx/starlette testclient. Let me try.

Also verify seed_data.py still imports models correctly (it uses models.get_connection, get_quizzes, create_quiz, init_db, DB_PATH — all re-exported). Good.

Let me run a TestClient check.
Пакет `models` работает (`DB_PATH` верный, `get_level()` = 3), 4 роутера подключены. Проверю ответы эндпоинтов через тест-клиент.


[Tool Use: execute_command]
Command: python -c "from fastapi.testclient import TestClient; import main; c=TestClient(main.app); print('health', c.get('/api/health').json()); print('level', c.get('/api/level').status_code); print('quizzes', c.get('/api/quizzes?limit=1').status_code); print('openapi paths', sorted(main.app.openapi()['paths']))"
Cwd: c:/Dev/quiz-factory/backend

---

**User:**

[Tool]
Command executed in terminal within working directory 'c:/Dev/quiz-factory/backend'. Exit code: 0
Output:
C:\Users\tohaa\AppData\Roaming\Python\Python314\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
health {'status': 'ok', 'admin_mode': False}
level 200
quizzes 200
openapi paths ['/api/admin/generate', '/api/health', '/api/level', '/api/quizzes', '/api/quizzes/{quiz_id}', '/api/quizzes/{quiz_id}/submit', '/api/reset']

<environment_details>
# VSCode Visible Files
backend\main.py

# VSCode Open Tabs
frontend/src/App.jsx,backend/schemas.py,backend/config.py,backend/models/db.py,backend/models/level.py,backend/models/quizzes.py,backend/models/__init__.py,backend/routers/__init__.py,backend/routers/health.py,backend/routers/quizzes.py,backend/routers/level.py,backend/routers/admin.py,backend/main.py

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T17:33:04.435Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать schemas.py с Pydantic-классами | Completed |
| 2 | Создать config.py с настройками окружения | Completed |
| 3 | Разбить models.py на пакет models/ (db, level, quizzes, __init__) | Completed |
| 4 | Вынести API-роуты в пакет routers/ (health, quizzes, level, admin) | Completed |
| 5 | Переписать main.py: только создание app, CORS, подключение роутеров | Completed |
| 6 | Удалить старый models.py | Completed |
| 7 | Проверить импорты/запуск | In Progress |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
All 7 endpoints present, health/level/quizzes return 200. The old running uvicorn process is still serving the old code (no reload). The user should restart it. Let me note that.

Let me mark todo complete and present completion. I should also mention that the running server (Terminal 2) needs restart since it was launched without --reload.

Let me finalize.
Все 7 эндпоинтов зарегистрированы, `health`/`level`/`quizzes` отвечают 200. Рефакторинг завершён.


[Tool Use: update_todo_list]
Todos: [x] Создать schemas.py с Pydantic-классами
[x] Создать config.py с настройками окружения
[x] Разбить models.py на пакет models/ (db, level, quizzes, __init__)
[x] Вынести API-роуты в пакет routers/ (health, quizzes, level, admin)
[x] Переписать main.py: только создание app, CORS, подключение роутеров
[x] Удалить старый models.py
[x] Проверить импорты/запуск

---

**User:**

[Tool]
Todo list updated successfully.
<environment_details>
# VSCode Visible Files
backend\main.py

# VSCode Open Tabs
frontend/src/App.jsx,backend/schemas.py,backend/config.py,backend/models/db.py,backend/models/level.py,backend/models/quizzes.py,backend/models/__init__.py,backend/routers/__init__.py,backend/routers/health.py,backend/routers/quizzes.py,backend/routers/level.py,backend/routers/admin.py,backend/main.py

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T17:33:08.853Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать schemas.py с Pydantic-классами | Completed |
| 2 | Создать config.py с настройками окружения | Completed |
| 3 | Разбить models.py на пакет models/ (db, level, quizzes, __init__) | Completed |
| 4 | Вынести API-роуты в пакет routers/ (health, quizzes, level, admin) | Completed |
| 5 | Переписать main.py: только создание app, CORS, подключение роутеров | Completed |
| 6 | Удалить старый models.py | Completed |
| 7 | Проверить импорты/запуск | Completed |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**




[Tool Use: attempt_completion]
Result: Разделил монолитные [`backend/main.py`](backend/main.py:1) и [`backend/models.py`](backend/models.py:1) на модули. Логика и контракты эндпоинтов сохранены без изменений.

## Новая структура backend/
```
backend/
├── main.py              # только app, CORS, lifespan, include_router
├── config.py            # настройки из .env (CORS_ORIGIN, ADMIN_MODE, USER_ID)
├── schemas.py           # Pydantic-классы запросов
├── routers/             # API-маршруты
│   ├── __init__.py
│   ├── health.py        # GET /api/health
│   ├── quizzes.py       # GET /api/quizzes, GET/POST /api/quizzes/{id}...
│   ├── level.py         # GET /api/level, POST /api/reset
│   └── admin.py         # POST /api/admin/generate
├── models/              # функции доступа к данным (пакет)
│   ├── __init__.py      # реэкспорт публичных имён
│   ├── db.py            # константы, get_connection, init_db
│   ├── level.py         # get_level, set_level, log_adaptation, reset...
│   └── quizzes.py       # create_quiz, get_quizzes, save_result...
├── ai_service.py
└── seed_data.py
```

## Что сделано
- **Pydantic-классы → [`backend/schemas.py`](backend/schemas.py:1)**: [`AnswerItem`](backend/schemas.py:6), [`SubmitRequest`](backend/schemas.py:13), [`GenerateRequest`](backend/schemas.py:20).
- **API-маршруты → [`backend/routers/`](backend/routers/__init__.py:1)**: каждый модуль отдаёт `APIRouter`, подключаемый через [`app.include_router()`](backend/main.py:32).
- **Функции из models.py → пакет [`backend/models/`](backend/models/__init__.py:1)**: разделены на подключение/схему ([`db.py`](backend/models/db.py:1)), уровень и журнал адаптации ([`level.py`](backend/models/level.py:1)), викторины/вопросы/результаты ([`quizzes.py`](backend/models/quizzes.py:1)). Публичные имена реэкспортированы в [`__init__.py`](backend/models/__init__.py:1), поэтому прежний `import models` и [`seed_data.py`](backend/seed_data.py:15) продолжают работать без правок.
- **Настройки → [`backend/config.py`](backend/config.py:1)**: вынесены, чтобы роуты и точка входа не зависели друг от друга и не возникал циклический импорт.
- Логика сортировки/адаптации и её константы перенесены в [`routers/quizzes.py`](backend/routers/quizzes.py:1).
- Старый `backend/models.py` удалён.

## Проверка
- `import main` проходит; `import models` работает (`DB_PATH` = `backend/quiz.db`, `get_level()` = 3).
- Все 7 эндпоинтов зарегистрированы: `/api/health`, `/api/quizzes`, `/api/quizzes/{quiz_id}`, `/api/quizzes/{quiz_id}/submit`, `/api/level`, `/api/reset`, `/api/admin/generate`.
- Через `TestClient`: `/api/health` → `{"status":"ok","admin_mode":false}`, `/api/level` и `/api/quizzes` → `200`.

Примечание: запущенный процесс uvicorn в Terminal 2 стартовал без `--reload`, поэтому обслуживает старый код — перезапустите его, чтобы подхватить новую структуру.

