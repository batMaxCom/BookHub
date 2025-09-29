from application.dto.author_dto import AuthorListRequestDto, AuthorResponseDto

from domain.ports.repositories.author_repo import AuthorRepository


class GetAuthorUseCase:
    def __init__(
            self,
            repository: AuthorRepository
    ):
        self.__author_repository = repository

    def handle(self) -> AuthorListRequestDto | list:
        author_list = self.__author_repository.all()
        if not author_list:
            return []
        return AuthorListRequestDto(
            items=[
                AuthorResponseDto(
                    id=author.id,
                    first_name=author.first_name.value,
                    last_name=author.last_name.value,
                    biography=author.biography,
                    author_photo_url=author.author_photo_url,
                    date_of_birth=author.date_of_birth,
                    country=author.country,
                )
                for author in author_list
            ]
        )
