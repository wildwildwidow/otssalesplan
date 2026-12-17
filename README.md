# OTS TEAM — Воронка продаж

Telegram Mini App для структурированной и прозрачной презентации этапов FD → RD5.
В проекте сохранены шесть этапов как учебная навигационная модель, но исключены ложные гарантии дохода,
фиктивные компенсации/налоги/комиссии и сценарии давления на клиента.

## Стек
- React + TypeScript + Vite
- FastAPI
- Railway: отдельные frontend и backend services
- Telegram WebApp SDK

## Запуск локально
Backend:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
Frontend:
```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

## GitHub
Загрузи содержимое архива в новый репозиторий GitHub. Не загружай `.env`, токены или секреты.

## Railway — Backend service
- Root Directory: `backend`
- Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Variables:
  - `APP_ENV=production`
  - `FRONTEND_ORIGIN=https://ТВОЙ-ФРОНТЕНД-ДОМЕН`
  - `BOT_TOKEN=ТОКЕН_ОТ_BOTFATHER`
  - `ADMIN_TOKEN=ДЛИННЫЙ_СЛУЧАЙНЫЙ_СЕКРЕТ`

## Railway — Frontend service
- Root Directory: `frontend`
- Build Command: `npm install && npm run build`
- Start Command: `npm run start -- --host 0.0.0.0 --port $PORT`
- Variables:
  - `VITE_API_URL=https://ТВОЙ-БЭКЕНД-ДОМЕН`

В Railway подключи свой домен к frontend service, включи HTTPS, затем пропиши его в `FRONTEND_ORIGIN` backend.
В BotFather настрой Menu Button URL на HTTPS-домен Mini App.

## Telegram Bot
Для полноценного автоматического ответа `/start` и меню используется `BOT_TOKEN`.
Не передавай токен в frontend, не публикуй его на GitHub.
Установи в BotFather описание, About и Menu Button, ведущую на адрес Mini App.

## Важно
Этот starter не принимает депозиты, не выдаёт реквизиты, не хранит платёжные данные и не обещает доходность.
До запуска реальных финансовых услуг необходимо подтвердить лицензирование, договоры, комиссии и налоговые требования.


## Переменные Railway — готовые значения для вставки

Создай **два отдельных сервиса** из одного GitHub-репозитория.

### 1) Backend service
Root Directory: `backend`
Start Command:
`uvicorn app.main:app --host 0.0.0.0 --port $PORT`

Добавь Variables (значения в угловых скобках замени своими):

```env
APP_ENV=production
FRONTEND_ORIGIN=https://<ТВОЙ-FRONTEND-DOMAIN>
BOT_TOKEN=<ТОКЕН-ОТ-BOTFATHER>
ADMIN_TOKEN=<ДЛИННЫЙ-СЛУЧАЙНЫЙ-СЕКРЕТ>
```

### 2) Frontend service
Root Directory: `frontend`
Build Command:
`npm install && npm run build`
Start Command:
`npm run start -- --host 0.0.0.0 --port $PORT`

Добавь Variables:

```env
VITE_API_URL=https://<ТВОЙ-BACKEND-DOMAIN>
```

### В каком порядке подключать
1. Сначала задеплой Backend и скопируй его публичный HTTPS-домен.
2. Добавь этот домен в `VITE_API_URL` Frontend.
3. Задеплой Frontend и скопируй его публичный HTTPS-домен.
4. В Backend замени `FRONTEND_ORIGIN` на домен Frontend.
5. Перезапусти оба сервиса после изменения Variables.
6. В BotFather установи Menu Button URL на HTTPS-домен Frontend.

**Важно:** это переменные окружения для текущего starter-проекта. В текущей версии `BOT_TOKEN` зарезервирован, но полноценный Telegram `/start`-обработчик и рассылка ещё не реализованы. `ADMIN_TOKEN` также пока не подключён к полноценной админ-панели. Не вставляй реальные секреты в GitHub и не отправляй их в чат.
