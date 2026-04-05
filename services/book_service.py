from typing import List, Optional, Dict
from uuid import UUID
from repository.book_repository import BookRepository
from schemas.book import BookCreate

class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    async def get_all_books(
        self,
        status: Optional[str] = None,
        author: Optional[str] = None,
        sort_by: Optional[str] = None,
        sort_order: str = "asc",
    ) -> List[Dict]:
        """Бізнес-логіка: отримання книг з фільтрами та сортуванням"""
        return await self.repository.get_all(status, author, sort_by, sort_order)

    async def get_book_by_id(self, book_id: UUID) -> Optional[Dict]:
        return await self.repository.get_by_id(book_id)

    async def create_book(self, book_create: BookCreate) -> Dict:
        book_data = book_create.model_dump()
        return await self.repository.add(book_data)

    async def delete_book(self, book_id: UUID):
        await self.repository.delete(book_id)