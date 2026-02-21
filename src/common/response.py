from typing import Generic, TypeVar, Optional, List
from pydantic import Field
from pydantic.generics import GenericModel

T = TypeVar("T")


class SuccessResponse(GenericModel, Generic[T]):
    status: str = Field(default="success")
    message: str
    data: Optional[T] = None


class PaginationMeta(GenericModel):
    page: int
    limit: int
    total: int
    totalPages: int


class PaginatedResponse(GenericModel, Generic[T]):
    status: str = Field(default="success")
    message: str
    data: List[T]
    meta: PaginationMeta
