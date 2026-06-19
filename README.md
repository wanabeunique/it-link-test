# Car API

REST API сервис для управления объявлениями автомобилей.

## Стек

- Python 3.12 / FastAPI / SQLAlchemy 2.0 (async) / PostgreSQL
- Alembic (миграции), Pydantic (валидация), asyncpg (драйвер)

## Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone <repo-url>
cd itlink-test
```

### 2. Установить зависимости

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Настроить PostgreSQL

Убедиться, что PostgreSQL запущен. Создать базу данных:

```bash
createdb cars
```

Скопировать `.env.example` в `.env` и при необходимости поправить строку подключения:

```bash
cp .env.example .env
```

### 4. Выполнить миграции

```bash
alembic upgrade head
```

### 5. Запустить приложение

```bash
uvicorn app.main:app --reload
```

Сервис доступен на http://localhost:8000.

Swagger-документация: http://localhost:8000/docs.

## Docker

```bash
docker compose up --build
```

Приложение будет доступно на http://localhost:8000. Миграции в Docker нужно выполнить вручную:

```bash
docker compose exec app alembic upgrade head
```

## API

### POST /car/create

Создаёт новое объявление.

```json
{
  "title": "Toyota Camry",
  "description": "Хорошее состояние",
  "price": 15000.00,
  "photo_url": "https://example.com/photo.jpg",
  "contacts": "+79991234567",
  "options": {
    "brand": "Toyota",
    "model": "Camry",
    "year": 2022,
    "body": "sedan",
    "mileage": 35000
  }
}
```

- `options` — необязательное. Если отсутствует или `null`, тех. характеристики не добавляются.
- Если `options` передан, все поля внутри обязательны.

Ответ: `201 Created`.

### GET /car/{id}

Возвращает данные одного объявления с характеристиками (если есть).

Ответ: `200 OK`.

### GET /car/list?page=1

Возвращает список объявлений с пагинацией (10 на страницу).

Параметр `page` — опциональный, по умолчанию `1`.

Ответ: `200 OK`.

```json
{
  "items": [ ... ],
  "page": 1,
  "page_size": 10,
  "total": 42
}
```

## Тесты

```bash
pytest tests/ -v
```
