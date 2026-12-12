# Users API

REST API для управления пользователями на Litestar и PostgreSQL. Контроллер содержит операции создания, получения, изменения и удаления пользователей.

Реализация пока не полностью соответствует условиям задания; подробности приведены ниже.

## Стек

- Python 3.14, Litestar 2, Granian
- PostgreSQL 16, SQLAlchemy, Advanced Alchemy, asyncpg
- Alembic, Docker Compose
- msgspec, Pydantic Settings и bcrypt

Зависимости приложения для Docker зафиксированы в `src/requirements.txt`; для локального управления зависимостями используется `uv` и файл `uv.lock`.

## Запуск в Docker

Потребуются Docker и Docker Compose. В корне проекта создайте файл `.env` из шаблона:

```bash
cp .env.template .env
```

`db` — имя сервиса PostgreSQL внутри сети Compose. Значение `DB__PG__PORT` используется и для подключения API внутри сети, и для публикации порта PostgreSQL на хосте; при текущей конфигурации используйте `5432`. Файл `.env` не включён в Git; не используйте приведённый пароль в рабочем окружении.

Из корня проекта выполните:

```bash
docker compose up -d --build
docker compose logs -f litestar-api
```

API публикуется на `http://localhost:8000`, Swagger UI — на `http://localhost:8000/schema/swagger`. Доступность API зависит от успешного запуска контейнера. Для остановки используйте `docker compose down`; данные PostgreSQL сохраняются в Docker volume `postgres_data`.

## Миграции

При старте контейнера скрипт `src/docker-entrypoint.sh` запускает `alembic upgrade head` перед сервером. Первоначальная миграция содержит определение таблицы `users`, включая `password_hash`. Ревизии в подкаталогах обнаруживаются рекурсивно.

## API

После применения миграции доступны следующие маршруты контроллера:

| Метод | Путь             | Назначение                      |
| ---------- | -------------------- | ----------------------------------------- |
| `GET`    | `/users`           | Список пользователей   |
| `POST`   | `/users`           | Создание пользователя |
| `GET`    | `/users/{user_id}` | Пользователь по ID          |
| `PATCH`  | `/users/{user_id}` | Частичное обновление   |
| `DELETE` | `/users/{user_id}` | Удаление                          |

Примеры запросов:

```bash
curl http://localhost:8000/users

curl -X POST http://localhost:8000/users \
  -H 'Content-Type: application/json' \
  -d '{"name":"Иван","surname":"Иванов","password":"example-password"}'

curl http://localhost:8000/users/1

curl -X PATCH http://localhost:8000/users/1 \
  -H 'Content-Type: application/json' \
  -d '{"name":"Александр"}'

curl -X DELETE http://localhost:8000/users/1
```

При создании передаются `name`, `surname` и `password`. При обновлении `password` можно передать в `PATCH`. Пароль хранится как bcrypt-хеш в поле PostgreSQL `BYTEA`, а хеш не включается в ответы API. Пустой пароль и пароль длиннее 72 байт в UTF-8 отклоняются. Используйте ID из ответа на создание вместо `1` в примерах. В реальном окружении передавайте пароль по HTTPS.

## Отличия от задания

- Используются Python 3.14 и `uv`, а не Python 3.12 и Poetry 1.8.3; версия Advanced Alchemy также отличается от указанной в задании.
- Таблица модели называется `users`, а не `user`; хеш пароля хранится в поле `password_hash`.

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
