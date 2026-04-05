from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
from uuid import UUID

class BookStatus(str, Enum):
    AVAILABLE = "available"
    ISSUED = "issued"

class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    author: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)
    status: BookStatus
    year: int = Field(..., gt=1000, lt=2100)

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: UUID