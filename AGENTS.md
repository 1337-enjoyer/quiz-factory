# Проект: Quiz Factory — каталог викторин с адаптацией

## О проекте
Веб-приложение, где админ генерирует викторины через AI, они попадают
в общий пул. Пользователь заходит на главную, видит список викторин,
отсортированный с учётом его уровня, выбирает и проходит. После
прохождения уровень пользователя меняется, и список на главной
перестраивается. Это тестовое задание, демонстрирующее адаптацию
поведения системы под данные.

## Роли
- Админ: генерирует викторины. Доступ через флаг ADMIN_MODE=true в .env,
  без аутентификации. Эндпоинт POST /api/admin/generate.
- Пользователь: один, user_id=1, без логина. Видит список, проходит,
  уровень меняется.

## Адаптация (один параметр — уровень пользователя)
Хранится в таблице user_level(user_id, level, updated_at).
Старт: level=3. Диапазон: 1..5.

Правила изменения после прохождения викторины:
- correct_rate > 0.8 → level += 1 (не выше 5)
- correct_rate < 0.5 → level -= 1 (не ниже 1)
- иначе → без изменений

Как уровень влияет на поведение:
- GET /api/quizzes сортирует викторины: подходящие под уровень выше,
  неподходящие ниже и помечаются recommended: false
- Соответствие: level 1-2 → easy, level 3 → medium, level 4-5 → hard

Каждое изменение уровня пишется в adaptation_log(id, user_id, quiz_id,
old_level, new_level, reason, created_at) с причиной (например
"correct_rate=40%").

Сброс: POST /api/reset возвращает level=3 и очищает adaptation_log.

## Стек
- Backend: FastAPI + SQLite (стандартный sqlite3, без ORM)
- Frontend: React (Vite) + Tailwind CSS v4 + axios
- AI: DeepSeek API основной, OpenTDB как fallback

## Структура папок
quiz-factory/
├── backend/
│   ├── main.py          # роуты FastAPI
│   ├── models.py        # таблицы SQLite, уровень, лог адаптации
│   ├── ai_service.py    # генерация вопросов (DeepSeek V4.1 Flash base_url(https://proxyapi.ru/))
│   └── quiz.db          # создаётся автоматически
└── frontend/
    └── src/
        ├── App.jsx
        └── api.js

## Таблицы
- quizzes(id, topic, difficulty, title, created_by, created_at)
- questions(id, quiz_id, question, options JSON, correct int, explanation)
- quiz_results(id, quiz_id, user_id, total, correct, created_at)
- user_level(user_id PRIMARY KEY, level INTEGER, updated_at)
- adaptation_log(id, user_id, quiz_id, old_level, new_level, reason, created_at)

## Эндпоинты
- GET /api/quizzes — список с сортировкой по уровню, поля: id, topic,
  difficulty, title, recommended, created_at
- GET /api/quizzes/{id} — вопросы викторины без правильных ответов
- POST /api/quizzes/{id}/submit — тело {"answers":[{"question_id":int,
  "selected":int}]}, возвращает total, correct, percent, old_level,
  new_level, changes (текстом)
- GET /api/level — текущий уровень и последние 5 записей adaptation_log
- POST /api/reset — сброс уровня к 3 и очистка adaptation_log
- POST /api/admin/generate — генерация викторины, только если
  ADMIN_MODE=true в .env, тело {"topic","difficulty","count","title"}
- GET /api/health

## Ограничения кода
- Не вводить дополнительных библиотек (в крайнем случае по согласованию)
- Все эндпоинты начинаются с /api/
- CORS разрешает http://localhost:5173
- Frontend без TypeScript, чистый JSX
- Никакой аутентификации, user_id=1 захардкожен