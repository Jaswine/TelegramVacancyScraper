from pydantic import BaseModel, Field, field_validator
from datetime import datetime


class VacancyParseRequest(BaseModel):
    channels: list[str] = Field(
        ...,
        description="Список @username каналов или ссылок/ID чатов",
    )
    keywords: list[str] = Field(
        ...,
        description="Список ключевых слов для фильтрации вакансий",
    )
    negative_keywords: list[str] = Field(
        description="Список негативных ключевых слов для фильтрации вакансий"
    )
    period: int = Field(
        default=30,
        ge=1,
        le=365,
        description="Глубина поиска в днях",
    )

    @field_validator("channels", mode="after")
    @classmethod
    def clean_items(cls, items: list[str]) -> list[str]:
        cleaned = [item.strip() for item in items if item and item.strip()]
        if not cleaned:
            raise ValueError("Список не должен состоять только из пустых строк")
        return cleaned


class VacancyParseSchema(BaseModel):
    id: int
    peer_id: str | int
    date: datetime
    message: str = ""
    views: int = Field(default=0)
    reply_button_url: str | None = None
    post_url: str | None = None

class VacancyParsePaginationSchema(BaseModel):
    page: int
    page_size: int
    total: int
    items: list[VacancyParseSchema]