# 📚 BookHub — Clean Architecture

Сервис управления книжным магазином, реализованный с использованием принципов Clean Architecture.
Проект демонстрирует построение масштабируемого backend-приложения с четким разделением ответственности между слоями.

# 🚀 Возможности

## Реализовано

- Регистрация авторов
- Регистрация книг
- Регистрация издательств
- Четкое разделение доменной и прикладной логики
- Абстракция через порты и адаптеры
- Покрытие тестами ключевых компонентов

## В разработке

- Аутентификация и авторизация
- Регистрация пользователей
- Учет остатков книг
- Управление продажами
- Расширение бизнес-логики
- Работа над архитектурой

# 🧠 Архитектура

Проект построен по принципам:
- Clean Architecture
- Dependency Inversion
- Domain-Driven Design (DDD)
- Ports & Adapters (Hexagonal Architecture)

# 📁 Структура проекта
```
bookhub-clean-architecture/
│
├── application/        # use cases и бизнес-логика
│   ├── common/
│   ├── dto/
│   ├── event/
│   ├── ports/
│   └── use_cases/
│       ├── author/
│       ├── book/
│       └── publisher/
│
├── domain/             # доменная модель
│   ├── entities/
│   ├── value_objects/
│   ├── common/
│   └── ports/
│
├── infrastructure/     # реализация адаптеров
│   ├── persistence/
│   │   ├── sqlalchemy/
│   │   ├── repositories/
│   │   └── migrations/
│   ├── adapters/
│   └── services/
│
└── presentation/       # API / интерфейсы
    ├── controllers/
    │   ├── rest/
    │   ├── graphql/
    │   └── cli/
    ├── middleware/
    └── schemas/
```

# 🛠️ Технологии

- Python 3.12+
- Flask — основной веб-фреймворк
- Flask-Apispec / Flasgger / Swagger UI — документация API
- SQLAlchemy 2.x — ORM
- Alembic — миграции базы данных
- PostgreSQL (psycopg2, asyncpg) — работа с БД
- Marshmallow — сериализация и валидация данных
- python-dotenv — управление конфигурацией
- pytest — тестирование