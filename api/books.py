from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from typing import List, Optional
from uuid import UUID
from schemas.book import Book, BookCreate, BookStatus
from services.book_service import BookService
from repository.book_repository import book_repository

router = APIRouter()

def get_book_service() -> BookService:
    return BookService(book_repository)

@router.get("/", response_model=List[Book], status_code=status.HTTP_200_OK)
async def get_all_books(
    status: Optional[BookStatus] = Query(None, description="Фільтр за статусом (available / issued)"),
    author: Optional[str] = Query(None, description="Фільтр за автором"),
    sort_by: Optional[str] = Query(None, enum=["title", "year"], description="Сортувати за: title або year"),
    sort_order: str = Query("asc", enum=["asc", "desc"]),
    service: BookService = Depends(get_book_service),
):
    """Отримати всі книги з фільтрацією та сортуванням"""
    books = await service.get_all_books(
        status=status.value if status else None,
        author=author,
        sort_by=sort_by,
        sort_order=sort_order,
    )
    return books

@router.get("/{book_id}", response_model=Book, status_code=status.HTTP_200_OK)
async def get_book_by_id(
    book_id: UUID = Path(..., description="UUID книги"),
    service: BookService = Depends(get_book_service),
):
    book = await service.get_book_by_id(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
async def create_book(
    book: BookCreate,
    service: BookService = Depends(get_book_service),
):
    return await service.create_book(book)

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_id: UUID = Path(..., description="UUID книги"),
    service: BookService = Depends(get_book_service),
):
    await service.delete_book(book_id)