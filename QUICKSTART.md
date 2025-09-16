# Быстрый старт

## Запуск с Docker (рекомендуется)

1. **Клонируйте проект и перейдите в директорию:**
   ```bash
   cd magazine
   ```

2. **Создайте файл .env:**
   ```bash
   cat > .env << EOF
   SECRET_KEY=django-insecure-9rz_p2xfmia@8q#^6fmm#$@442j$l#te=uljo^k5f2q69s2n-z
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0
   DB_NAME=magazine_db
   DB_USER=postgres
   DB_PASSWORD=postgres
   DB_HOST=db
   DB_PORT=5432
   EMAIL_HOST=mailhog
   EMAIL_PORT=1025
   EMAIL_USE_TLS=False
   DEFAULT_FROM_EMAIL=noreply@magazine.com
   EOF
   ```

3. **Запустите проект:**
   ```bash
   docker-compose up --build
   ```

4. **В отдельном терминале создайте суперпользователя:**
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

5. **Загрузите тестовые данные:**
   ```bash
   docker-compose exec web python manage.py load_sample_data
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
