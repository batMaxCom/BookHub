from application.common.application_error import ApplicationError, AppErrorType
from application.dto.author_dto import AuthorResponseDto

from application.common.const import errors as text
from domain.entities.author.value_objects.author_id import AuthorId
from domain.ports.repositories.author_repo import AuthorRepository


class GetAuthorUseCase:
    def __init__(
            self,
            repository: AuthorRepository
    ):
        self.__author_repository = repository

    def handle(self, author_id: AuthorId) -> AuthorResponseDto:
        author = self.__author_repository.with_author_id(
            author_id=author_id
        )
        if not author:
            raise ApplicationError(
                type=AppErrorType.NOT_FOUND,
                message=text.AUTHOR_NOT_FOUND
            )
        return AuthorResponseDto(
            id=author.id,
            first_name=author.first_name.value,
            last_name=author.last_name.value,
            biography=author.biography,
            author_photo_url=author.author_photo_url,
            date_of_birth=author.date_of_birth,
            country=author.country,
        )
