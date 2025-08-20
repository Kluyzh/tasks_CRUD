# Проект: Менеджер задач

Docker-контейнеризованное приложение для управления задачами с использованием Django REST Framework, PostgreSQL и Nginx.

## Стек технологий

- **Backend**: Django REST Framework
- **Database**: PostgreSQL
- **Web Server**: Nginx
- **Testing**: Pytest
- **Containerization**: Docker + Docker Compose

## Функциональность

- RESTful API для CRUD операций с задачами
- Аутентификация и авторизация
- Тестирование с помощью Pytest
- Статическая файловая serving через Nginx

## Быстрый старт

1. Клонируйте репозиторий:
```bash
git clone git@github.com:Kluyzh/tasks_CRUD.git
cd tasks_CRUD
```

2. Запустите сервисы:
```
bash
docker compose up -d
```
3. В отдельном терминале выполните миграции:
```
bash
docker compose exec backend python manage.py migrate
```
4. Соберите статические файлы:
```
bash
docker compose exec backend python manage.py collectstatic
```
5. Приложение будет доступно по адресу:
```
http://localhost:8000
```
6. Тестирование
Для запуска тестов выполните:
```
bash
docker compose exec backend pytest
```
7. API Endpoints
```
GET /api/tasks/ - список задач

POST /api/tasks/ - создание задачи

GET /api/tasks/{id}/ - детали задачи

PUT /api/tasks/{id}/ - обновление задачи

DELETE /api/tasks/{id}/ - удаление задачи
```
