from application.common.application_error import ApplicationError, AppErrorType
from application.dto.author_dto import AuthorCreateRequestDto


from application.common.const import errors as text
from domain.entities.author.factory import AuthorFactory
from domain.entities.author.value_objects.author_id import AuthorId
from domain.ports.repositories.author_repo import AuthorRepository


class CreateAuthorUseCase:
    def __init__(
            self,
            repository: AuthorRepository,
            factory: AuthorFactory
    ):
        self.__author_repository = repository
        self.__author_factory = factory


    def handle(self, request: AuthorCreateRequestDto) -> AuthorId:
         author = self.__author_factory.create_author(**request.to_dict()) # создаем автора какDomain объект

         if self.__author_repository.with_author_name(author.first_name, author.last_name): # проверяем есть ли автор с таким именем
             raise ApplicationError(
                 type=AppErrorType.CONFLICT,
                 message=text.AUTHOR_ALREADY_EXIST
             )

         self.__author_repository.add(author) # добавляем через репозиторий

         return author.id
