
# Users API

REST API для управления пользователями на Litestar и PostgreSQL. Контроллер содержит операции создания, получения, изменения и удаления пользователей.

> Текущее состояние: проект не готов к проверке CRUD на чистой базе. Имеющаяся миграция не создаёт таблицу и при обнаружении удаляет `users`. Перед использованием базы её необходимо исправить. Реализация пока не полностью соответствует условиям задания; подробности ниже.

## Стек

- Python 3.14, Litestar 2, Granian
- PostgreSQL 16, SQLAlchemy, Advanced Alchemy, asyncpg
- Alembic, Docker Compose
- msgspec и Pydantic Settings

Зависимости приложения для Docker зафиксированы в `src/requirements.txt`; для локального управления зависимостями используется `uv` и файл `uv.lock`.

## Запуск в Docker

Потребуются Docker и Docker Compose. В корне проекта создайте файл `.env` с параметрами для локальной разработки:

```dotenv
DB__PG__HOST=db
DB__PG__PORT=5432
DB__PG__USER=users
DB__PG__PASSWORD=local_password
DB__PG__NAME=users
```

`db` — имя сервиса PostgreSQL внутри сети Compose. Значение `DB__PG__PORT` используется и для подключения API внутри сети, и для публикации порта PostgreSQL на хосте; при текущей конфигурации используйте `5432`. Файл `.env` не включён в Git; не используйте приведённый пароль в рабочем окружении.

Из корня проекта выполните:

```bash
docker compose up -d --build
docker compose logs -f litestar-api
```

API публикуется на `http://localhost:8000`, Swagger UI — на `http://localhost:8000/schema/swagger`. Доступность API зависит от успешного запуска контейнера. Для остановки используйте `docker compose down`; данные PostgreSQL сохраняются в Docker volume `postgres_data`.

## Миграции

При старте контейнера скрипт `src/docker-entrypoint.sh` запускает `alembic upgrade head` перед сервером. Однако текущая миграция `src/migrations/versions/2026/10/29_1417_16_65e1c8a301f0_create_users_table.py` содержит `drop_table("users")` в `upgrade()`, а рекурсивный поиск миграций в `src/alembic.ini` выключен. Поэтому на чистой базе таблица автоматически не создаётся. **Не включайте поиск этой миграции и не применяйте её к базе с данными, пока она не исправлена.**

Для корректной автогенерации миграций модель `User` должна быть импортирована до обращения к `target_metadata` в `src/migrations/env.py`.

## API

После исправления и применения миграции доступны следующие маршруты контроллера:

| Метод | Путь | Назначение |
| --- | --- | --- |
| `GET` | `/users` | Список пользователей |
| `POST` | `/users` | Создание пользователя |
| `GET` | `/users/{user_id}` | Пользователь по ID |
| `PATCH` | `/users/{user_id}` | Частичное обновление |
| `DELETE` | `/users/{user_id}` | Удаление |

Примеры запросов:

```bash
curl http://localhost:8000/users

curl -X POST http://localhost:8000/users \
  -H 'Content-Type: application/json' \
  -d '{"name":"Иван","surname":"Иванов"}'

curl http://localhost:8000/users/1

curl -X PATCH http://localhost:8000/users/1 \
  -H 'Content-Type: application/json' \
  -d '{"name":"Александр"}'

curl -X DELETE http://localhost:8000/users/1
```

При создании передаются `name` и `surname`; поля `id`, `created_at` и `updated_at` исключены из входного DTO. Используйте ID из ответа на создание вместо `1` в примерах.

## Отличия от задания

- Используются Python 3.14 и `uv`, а не Python 3.12 и Poetry 1.8.3; версия Advanced Alchemy также отличается от указанной в задании.
- Таблица модели называется `users`, а не `user`; поле `password` не реализовано.
- Первоначальную миграцию необходимо исправить и проверить на чистой базе.

## Структура

```text
src/
  app.py                 # приложение Litestar
  config.py              # конфигурация из переменных окружения
  db.py                  # конфигурация SQLAlchemy
  users/                 # контроллер, DTO, модель и сервис
  migrations/            # окружение и ревизии Alembic
  Dockerfile
  docker-entrypoint.sh
docker-compose.yaml
```
