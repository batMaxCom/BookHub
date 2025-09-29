from sqlalchemy import Boolean, Column, DateTime, Integer, String, Table
from sqlalchemy.orm import composite

from domain.entities.author.author import Author
from domain.entities.author.value_objects.author_name import AuthorName
from infrastructure.persistence.sqlalchemy.models.base import MAPPER_REGISTRY

AUTHOR_TABLE = Table(
    "authors",
    MAPPER_REGISTRY.metadata,
    Column("author_id", Integer, primary_key=True),
    Column("first_name", String(length=15), unique=True, nullable=False),
    Column("last_name", String(length=12), nullable=False),
    Column("biography", String(length=12), nullable=False),
    Column("author_photo_url", String(length=12), nullable=False),
    Column("date_of_birth", DateTime(timezone=True), nullable=False),
    Column("country", String(length=12), nullable=False),
    Column("hidden", Boolean, default=False, nullable=False),
    Column("created_at", DateTime(timezone=True), nullable=False),
    Column("updated_at", DateTime(timezone=True), nullable=False),
)

def map_author_table() -> None:
    MAPPER_REGISTRY.map_imperatively(
        Author,
        AUTHOR_TABLE,
        properties={
            "id": AUTHOR_TABLE.c.author_id,
            "first_name": AUTHOR_TABLE.c.first_name,
            "last_name": AUTHOR_TABLE.c.last_name,
            "biography": AUTHOR_TABLE.c.biography,
            "author_photo_url": AUTHOR_TABLE.c.author_photo_url,
            "date_of_birth": AUTHOR_TABLE.c.date_of_birth,
            "country": AUTHOR_TABLE.c.country,
            "hidden": AUTHOR_TABLE.c.hidden,
            "created_at": AUTHOR_TABLE.c.created_at,
            "updated_at": AUTHOR_TABLE.c.updated_at
        },
    )

