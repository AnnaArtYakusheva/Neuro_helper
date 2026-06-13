# Нейропомощник

Простое веб-приложение для генерации планов, чек-листов, идей и объяснений с помощью AI.

## Что умеет

- принимает запрос пользователя;
- поддерживает 4 режима: план, чек-лист, идеи, объяснение;
- отправляет запрос на backend FastAPI;
- backend обращается к OpenRouter;
- выводит ответ на странице.

## Технологии

- React
- Vite
- FastAPI
- OpenRouter
- Docker

## Настройка `.env`

Скопируйте пример:

```bash
cp .env.example .env
```

Заполните:

```env
OPENROUTER_API_KEY=...
OPENROUTER_MODEL=google/gemini-2.5-flash-lite
```

## Запуск через Docker

```bash
docker compose up --build
```

Откройте:

```text
http://localhost:8080
```

## Проверка health endpoint

```text
http://localhost:8080/healthz
```

Ожидаемый ответ:

```text
ok
```

## Локальный dev-запуск без Docker

Backend:

```bash
cd backend
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

## Сборка frontend

```bash
cd frontend
npm run build
```

## Важное замечание

`.env` содержит API-ключ и не должен попадать в git.

## Примечание

Название модели OpenRouter может меняться со временем.
Если возникает ошибка 400/404 при обращении к модели,
проверьте актуальное имя модели в OpenRouter.

Проверенная модель на момент разработки:

google/gemini-2.5-flash-lite
