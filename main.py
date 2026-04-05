from fastapi import FastAPI
from api.books import router as books_router

app = FastAPI(title="Library API - Лабораторна 1")

app.include_router(books_router, prefix="/books", tags=["books"])

@app.get("/")
async def root():
    return {"message": "Лабораторна 1 FastAPI готова! Відкрий /docs"}