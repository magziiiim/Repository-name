from fastapi import FastAPI
from .db.db import init_db
from .api import books, categories

app = FastAPI(
    title="Книжный API на FastAPI",
    description="API для управления каталогом книг и категорий.",
    version="1.0.0"
)

app.include_router(categories.router)
app.include_router(books.router)

@app.get("/health", tags=["System"])
def health_check():
    return {"status": "ok"}