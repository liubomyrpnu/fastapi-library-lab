# Лабораторна робота 1 - Ознайомлення з FastAPI

## Опис проекту
REST API для управління книгами в бібліотеці.  
Основна сутність — **Book**.

### Атрибути книги
- `id` — UUID (генерується автоматично при додаванні)
- `title` — назва книги
- `author` — автор
- `description` — опис (необов’язково)
- `status` — статус книги (`available` / `issued`)
- `year` — рік випуску

### Виконані вимоги лабораторної
- ✅ 4 основних ендпоінти (GET all, GET by ID, POST, DELETE)
- ✅ DELETE є **ідемпотентним** (завжди повертає 204)
- ✅ Фільтрація за `status` та `author`
- ✅ Сортування за `title` та `year`
- ✅ Валідація вхідних даних за допомогою **Pydantic**
- ✅ Асинхронний код (`async / await`)
- ✅ Зберігання даних у `List[Dict]` (без бази даних)
- ✅ Написані юніт-тести (6 тестів)

### Технології
- **FastAPI**
- **Pydantic**
- **Uvicorn**
- **pytest** + **TestClient**

### Структура проекту
```bash
fastapi-library-lab/
├── main.py
├── api/
│   └── books.py
├── schemas/
│   └── book.py
├── services/
│   └── book_service.py
├── repository/
│   └── book_repository.py
├── models/
├── tests/
│   └── test_books.py
└── README.md

## Як запустити проект
Активувати віртуальне середовище:
PowerShell venv\Scripts\activate

Запустити сервер:
PowerShell uvicorn main:app --reload

Відкрити документацію:
→ http://127.0.0.1:8000/docs

Запуск тестів:
PowerShell pytest -v

## Приклад запиту

POST /books

{
  "title": "Кобзар",
  "author": "Тарас Шевченко",
  "description": "Збірка віршів",
  "status": "available",
  "year": 1840
}