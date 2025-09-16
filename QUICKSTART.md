# Быстрый старт

## Запуск с Docker (рекомендуется)

1. **Одна команда:**
   ```bash
   docker compose up --build
   ```
   Проект сам создаст `logs/`, применит миграции и запустит сервер.

2. **(Опционально) Создайте суперпользователя:**
   ```bash
   docker compose exec web python manage.py createsuperuser
   ```

3. **(Опционально) Загрузите тестовые данные:**
   ```bash
   docker compose exec web python manage.py load_sample_data
   ```

## Проверка работы

- **API**: http://localhost:8000/api/furniture/
- **Админка**: http://localhost:8000/admin/
- **MailHog**: http://localhost:8025/

## Тестирование API

```bash
# Получить список мебели
curl http://localhost:8000/api/furniture/

# Создать заказ
curl -X POST http://localhost:8000/api/orders/create/ \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "furniture_ids": [1, 2]}'

# Получить заказы клиента
curl "http://localhost:8000/api/orders/?email=test@example.com"
```
