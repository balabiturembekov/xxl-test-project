# Веб-сервис для мебельного магазина

REST API для мебельного магазина, позволяющий просматривать каталог мебели и создавать заказы.

## Технологии

- **Backend**: Django + Django REST Framework
- **База данных**: PostgreSQL
- **Контейнеризация**: Docker + docker-compose
- **Email**: MailHog для тестирования

## Функционал

### Модели
- **Furniture** (мебель): название, цена, категория
- **Order** (заказ): email клиента, список товаров, общая сумма, дата создания
- **OrderItem** (товар в заказе): связь заказа с мебелью, количество, цена

### API Endpoints

#### Мебель
- `GET /api/furniture/` — список всей мебели
  - Параметры фильтрации: `?category=table` (фильтр по категории)
  - Параметры поиска: `?search=стол` (поиск по названию и категории)
- `GET /api/furniture/{id}/` — информация о конкретном товаре

#### Заказы
- `POST /api/orders/create/` — создание заказа
  ```json
  {
    "email": "customer@example.com",
    "furniture_ids": [1, 2, 3]
  }
  ```
- `GET /api/orders/` — список заказов по email клиента
  - Параметр: `?email=customer@example.com`

## Запуск проекта

### С помощью Docker (рекомендуется)

1. Клонируйте репозиторий:
   ```bash
   git clone <repository-url>
   cd magazine
   ```

2. Создайте файл `.env` на основе `.env.example`:
   ```bash
   cp .env.example .env
   ```

3. Запустите проект:
   ```bash
   docker-compose up --build
   ```

4. Создайте суперпользователя (в отдельном терминале):
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

5. Добавьте тестовые данные (опционально):
   ```bash
   docker-compose exec web python manage.py shell
   ```
   ```python
   from api.models import Furniture
   Furniture.objects.create(name="Деревянный стол", price=15000, category="стол")
   Furniture.objects.create(name="Офисное кресло", price=8000, category="стул")
   Furniture.objects.create(name="Угловой диван", price=45000, category="диван")
   ```

### Локальный запуск

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Настройте PostgreSQL и создайте базу данных `magazine_db`

3. Создайте файл `.env` с настройками базы данных

4. Выполните миграции:
   ```bash
   python manage.py migrate
   ```

5. Создайте суперпользователя:
   ```bash
   python manage.py createsuperuser
   ```

6. Запустите сервер:
   ```bash
   python manage.py runserver
   ```

## Доступ к сервисам

- **API**: http://localhost:8000/api/
- **Админка**: http://localhost:8000/admin/
- **MailHog Web UI**: http://localhost:8025/ (для просмотра отправленных email)

## Примеры использования API

### Получить список мебели
```bash
curl http://localhost:8000/api/furniture/
```

### Получить мебель по категории
```bash
curl "http://localhost:8000/api/furniture/?category=стол"
```

### Создать заказ
```bash
curl -X POST http://localhost:8000/api/orders/create/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "customer@example.com",
    "furniture_ids": [1, 2]
  }'
```

### Получить заказы клиента
```bash
curl "http://localhost:8000/api/orders/?email=customer@example.com"
```

## Опциональные функции

### Фильтрация мебели
- Фильтрация по категории: `?category=стол`
- Поиск по названию и категории: `?search=деревянный`

### Email уведомления
- При создании заказа автоматически отправляется email клиенту
- Email содержит детали заказа: список товаров и общую сумму
- Для тестирования используется MailHog

### Логирование
- Логи записываются в файл `logs/django.log`
- Логируются все операции с заказами
- Ошибки отправки email также логируются

## Структура проекта

```
magazine/
├── api/                    # Приложение API
│   ├── models.py          # Модели данных
│   ├── serializers.py     # Сериализаторы
│   ├── views.py           # Представления API
│   └── urls.py            # URL маршруты API
├── magazine/              # Настройки Django
│   ├── settings.py        # Конфигурация
│   └── urls.py            # Основные URL маршруты
├── Dockerfile             # Конфигурация Docker
├── docker-compose.yml     # Конфигурация docker-compose
├── requirements.txt       # Python зависимости
└── README.md             # Документация
```

## Переменные окружения

Создайте файл `.env` со следующими переменными:

```env
# Django settings
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

# Database settings
DB_NAME=magazine_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Email settings
EMAIL_HOST=localhost
EMAIL_PORT=1025
EMAIL_USE_TLS=False
DEFAULT_FROM_EMAIL=noreply@magazine.com
```

## Разработка

### Добавление новых моделей
1. Создайте модель в `api/models.py`
2. Создайте миграцию: `python manage.py makemigrations`
3. Примените миграцию: `python manage.py migrate`

### Тестирование
```bash
python manage.py test
```

### Сбор статических файлов
```bash
python manage.py collectstatic
```
