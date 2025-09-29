from pathlib import Path

from flasgger import swag_from
from flask import Blueprint, request, jsonify

from application.dto.author_dto import AuthorCreateRequestDto
from application.use_cases.author.create_author_use_case import CreateAuthorUseCase
from infrastructure.adapters.checkers.author_checker import AuthorCheckerImpl
from infrastructure.adapters.id_generator import IdGeneratorImpl
from infrastructure.adapters.time_provider import TimeProviderImpl
from infrastructure.persistence.factory.author_factory import AuthorFactoryImpl
from infrastructure.persistence.repositories.author_repo import SqlAlchemyAuthorRepositoryImpl
from infrastructure.persistence.sqlalchemy.engine import session_usage
from presentation.schemas.author import CreateAuthorSchema

author_blueprint = Blueprint('author', __name__)
author_schema = CreateAuthorSchema()

BASE_DIR = Path(__file__).parent


@author_blueprint.post("/author")
@swag_from('swagger/author/create_author.yml')
def create_author():
    data = request.get_json()
    author = author_schema.load(data)
    # 1. DI
    with session_usage() as session:
        repository = SqlAlchemyAuthorRepositoryImpl(session)
        author_checker = AuthorCheckerImpl(session)
        author_id_generator = IdGeneratorImpl(author_checker)
        time_provider = TimeProviderImpl()
        factory = AuthorFactoryImpl(
            author_id_generator,
            time_provider
        )
        # 2. Валидация входных данных
        create_dto = AuthorCreateRequestDto(**author)

        # 3. Вызов Use Case
        result = CreateAuthorUseCase(
            repository=repository,
            factory=factory
        ).handle(create_dto)

        # 4. Маппинг ответа
        return jsonify(result)
