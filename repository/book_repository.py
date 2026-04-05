from typing import List, Dict, Optional
from uuid import UUID, uuid4

class BookRepository:
    def __init__(self):
        self.books: List[Dict] = []

    async def get_all(
        self,
        status: Optional[str] = None,
        author: Optional[str] = None,
        sort_by: Optional[str] = None,
        sort_order: str = "asc"
    ) -> List[Dict]:
        result = self.books[:]

       
        if status:
            result = [b for b in result if b.get("status") == status]
        if author:
            result = [b for b in result if b.get("author", "").lower() == author.lower()]

    
        if sort_by in ["title", "year"]:
            reverse = sort_order.lower() == "desc"
            key = lambda x: x.get("title", "").lower() if sort_by == "title" else x.get("year", 0)
            result = sorted(result, key=key, reverse=reverse)

        return result

    async def get_by_id(self, book_id: UUID) -> Optional[Dict]:
        for book in self.books:
            if book.get("id") == book_id:
                return book
        return None

    async def add(self, book_data: Dict) -> Dict:
        book_data["id"] = uuid4()
        self.books.append(book_data)
        return book_data

    async def delete(self, book_id: UUID):
        self.books = [b for b in self.books if b.get("id") != book_id]


book_repository = BookRepository()