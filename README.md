# Incident Accounting API

API-сервис для учёта инцидентов, поступающих от операторов, мониторинга или партнёров.  
Сервис позволяет создавать, просматривать и обновлять инциденты.  
Реализовано на **FastAPI + SQLAlchemy + Alembic + PostgreSQL**, с упаковкой в **Docker Compose**.

---

## Стек технологий

- **Python 3.12**
- **FastAPI**
- **SQLAlchemy 2.0**
- **Alembic**
- **PostgreSQL 16**
- **Docker & docker-compose**
- **Pydantic v2**
- **Ruff + mypy** для анализа кода

---

## Как запустить проект

### 1. Клонировать репозиторий
```bash
git clone https://github.com/MalkovGN/incident-accounting.git
cd incident-accounting
```

### 2. Создать `.env` файл

Создай файл `.env` в корне проекта со следующим содержимым:

```env
DB__USER=incident_user
DB__PASSWORD=incident_pass
DB__HOST=db
DB__PORT=5432
DB__NAME=incident_db

APP__HOST=0.0.0.0
APP__PORT=8000
```

### 3. Запустить с помощью Docker Compose

```bash
docker compose up --build -d
```

После сборки сервис будет доступен по адресу: http://localhost:8000

Swagger-документация: http://localhost:8000/docs

 
## Основные эндпоинты 
### Создать инцидент
```json
POST /api/v1/incidents
```

Пример тела запроса:
```
{
  "description": "Самокат #42 не в сети",
  "source": "operator",
  "status": "open"
}
```

Пример ответа:
```
{
  "id": 1,
  "description": "Самокат #42 не в сети",
  "source": "operator",
  "status": "open",
  "created_at": "2025-11-10T12:00:00"
}
```
### Получить список инцидентов
```
GET /api/v1/incidents?status=open
```
Пример ответа:
```
[
  {
    "id": 1,
    "description": "description",
    "source": "operator",
    "status": "open",
    "created_at": "2025-11-10T12:00:00"
  }
]
```

### Обновить статус инцидента
```
PATCH /api/v1/incidents/{id}
```
Пример тела:
```
{
  "status": "resolved"
}
```

Пример ответа:
```
{
  "id": 1,
  "description": "Самокат #42 не в сети",
  "source": "operator",
  "status": "resolved",
  "created_at": "2025-11-10T12:00:00"
}
```

 
## Полезные команды
### Проверка кода линтером Ruff
```
ruff check . --fix
```

### Проверка типов с mypy
```
mypy .
```

