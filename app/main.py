import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.db.db import SessionLocal
from app.db.crud import get_categories, get_all_books

def main():
    db = SessionLocal()
    
    try:
        categories = get_categories(db)
        print("\n═══════════")
        print(" КАТЕГОРИИ ")
        print("═══════════")
        if categories:
            for cat in categories:
                print(f"ID: {cat.id} | Название: {cat.title}")
        else:
            print("Категории не найдены.")
        books = get_all_books(db)
        print("\n═══════")
        print(" КНИГИ ")
        print("═══════")
        if books:
            for book in books:
                print(f"ID: {book.id} | Название: {book.title[:30]}... | Цена: {book.price} | Категория ID: {book.category_id}")
        else:
            print("Книги не найдены.")
        print("\n═════════════════════")
        print(" КНИГИ ПО КАТЕГОРИЯМ ")
        print("═════════════════════")
        for cat in categories:
            print(f"\nКатегория: {cat.title}")
            for book in cat.books:
                 print(f"  -> {book.title} (Цена: {book.price})")
    except Exception as e:
        print(f"\nПроизошла КРИТИЧЕСКАЯ ошибка при чтении БД: {e}")
    finally:
        db.close()
if __name__ == "__main__":
    main()