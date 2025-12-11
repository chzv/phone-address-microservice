# Phone-Address Microservice (FastAPI + Redis)

---
Микросервис для хранения и управления связками "телефон - адрес" в Redis.

## Стек
- FastAPI
- Redis
- Python

## Контракт API

Базовый префикс: `/api/v1`

### 1) Просмотр данных
**GET** `/api/v1/phones/{phone}`

**200**
```json
{
  "phone": "+79991234567",
  "address": "Moscow, Tverskaya 1"
}
```
404 если телефон не найден.

### 2) Создание новой записи
**POST** /api/v1/phones
```json
{
  "phone": "+79991234567",
  "address": "Moscow, Tverskaya 1"
}
```
Поведение:

201 если создано успешно

409 если телефон уже существует

Дополнительно поддержан режим upsert:

POST /api/v1/phones?upsert=true
200 если запись существовала и была обновлена

### 3) Обновление существующей записи
**PUT** /api/v1/phones/{phone}
```json
{
  "address": "Moscow, Arbat 10"
}
```
200 если обновлено

404 если телефон не найден

### 4) Удаление записи (опционально)
DELETE /api/v1/phones/{phone}

204 если удалено

404 если телефон не найден

### Локальный запуск (без Docker)
#### Запусти Redis локально (например, через Docker):

docker run --rm -p 6379:6379 redis:7-alpine

#### Установи зависимости:
pip install -r requirements.txt

#### Создай .env:
REDIS_URL=redis://localhost:6379/0

#### Запусти API:
uvicorn app.main:app --reload

#### Открой документацию:
http://localhost:8000/docs

### Запуск через Docker Compose
```json
docker-compose up --build
```
Примеры запросов
```json
Создать:
curl -X POST http://localhost:8000/api/v1/phones \
  -H "Content-Type: application/json" \
  -d '{"phone":"+79991234567","address":"Moscow, Tverskaya 1"}'
  
Получить:
curl http://localhost:8000/api/v1/phones/+79991234567

Обновить:
curl -X PUT http://localhost:8000/api/v1/phones/+79991234567 \
  -H "Content-Type: application/json" \
  -d '{"address":"Moscow, Arbat 10"}'
  
Удалить:
curl -X DELETE http://localhost:8000/api/v1/phones/+79991234567
```
### Примечания по реализации
В Redis используется простая модель хранения:

ключ: phone

значение: строка address

---
