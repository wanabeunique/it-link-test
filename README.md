# Car API

REST API сервис для управления объявлениями автомобилей.

## Стек

- Python 3.12 / FastAPI / SQLAlchemy 2.0 (async) / PostgreSQL
- Alembic (миграции), Pydantic (валидация), asyncpg (драйвер)

## Установка и запуск

```bash
git clone <repo-url>
cd itlink-test
docker compose up --build
```

Приложение доступно на http://localhost:8000. Миграции выполняются автоматически.

Swagger-документация: http://localhost:8000/docs.

## API

### POST /car/create

Создаёт новое объявление. Ответ: `201 Created`.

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

### GET /car/{id}

Возвращает данные одного объявления. Ответ: `200 OK`.

### GET /car/list?page=1

Cписок объявлений с пагинацией (10 на страницу). `page` — опциональный, по умолчанию `1`.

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
docker compose exec app pytest tests/ -v
```
