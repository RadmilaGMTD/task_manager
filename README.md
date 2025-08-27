# task_manager
task_manager - менеджер задач с REST API, построенный на Django и Django REST Framework.

# Возможности
CRUD операции для задач

Статусы задач: Создано, В работе, Завершено

Автоматические поля: UUID, дата создания, дата изменения

Docker-контейнеризация с PostgreSQL, Gunicorn и Nginx

Swagger/Redoc документация API

Полное покрытие тестами (pytest)

# Технологический стек

* Backend: Django 5.2, Django REST Framework

* База данных: PostgreSQL

* Сервер приложений: Gunicorn

* Веб-сервер: Nginx

* Контейнеризация: Docker, Docker Compose

* Документация: drf-yasg (Swagger/Redoc)

* Тестирование: pytest


## Запуск проекта через Docker Compose

1. Клонируйте репозиторий:
```
git@github.com:RadmilaGMTD/task_manager.git
```
2. Создайте файл .env в корне проекта на основе примера `.env.example`

3. Запустите проект командой:
```
docker-compose up --build
```
4. После запуска выполните миграции:
```
docker-compose exec web python manage.py migrate
```
5. После запуска веб-приложение будет доступно по адресу: http://localhost

## Локальный запуск (для разработки)

1. Установите зависимости:

bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt

2. Настройте базу данных:

* Установите PostgreSQL
* Создайте базу данных task_manager
* Настройте доступ в .env


## Важные команды
bash
- Остановка всех контейнеров
```docker-compose down```

- Просмотр запущенных контейнеров
```docker-compose ps```

- Пересборка конкретного сервиса
```docker-compose up -d --build doccheck```

- Очистка системы Docker
```docker system prune -a --volumes```

## Проверка работоспособности сервисов

1. Django-приложение (web)
Откройте в браузере: http://localhost:8000/swagger/

Войдите с данными суперпользователя

2. API endpoints
Получить список задач / Создать задачу

* GET/POST /tasks/

Получить/Обновить/Удалить задачу

* GET/PUT/PATCH/DELETE /tasks/{uuid}/


3. PostgreSQL (db)
Подключитесь к БД для проверки:

```
docker-compose exec db psql -U your_db_user -d your_db_name
```

## Дополнительные команды:

Для просмотра запущенных контейнеров:

`docker-compose ps`

Для просмотра логов всех контейнеров:

`docker-compose logs`

Для остановки сервисов и удаления контейнеров:

`docker-compose down`

## Тестирование

* Запуск тестов:

```patest```

## Документация
Доступна по адресу: `/swagger/` и `/redoc/`
