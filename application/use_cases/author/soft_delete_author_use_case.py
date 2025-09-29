from application.common.application_error import ApplicationError, AppErrorType
from domain.entities.author.value_objects.author_id import AuthorId
from domain.ports.repositories.author_repo import AuthorRepository
from application.common.const import errors as text


class SoftDeleteAuthorUseCase:
    def __init__(
            self,
            repository: AuthorRepository
    ):
        self.__author_repository = repository

    def handle(self, author_id: AuthorId) -> None:
        if not self.__author_repository.with_author_id(author_id):
            raise ApplicationError(
                type=AppErrorType.NOT_FOUND,
                message=text.AUTHOR_NOT_FOUND
            )
        self.__author_repository.soft_delete(author_id)
