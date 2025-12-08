import sys
import os
from decimal import Decimal
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.db.db import init_db as create_tables_if_not_exist, SessionLocal
from app.db.crud import create_category, create_book, get_category_by_title
from app.schemas import CategoryCreate, BookCreate
def init_db_with_data():
    create_tables_if_not_exist()
    db = SessionLocal()
    try:
        category_fant = get_category_by_title(db, title="Фантастика")
        if not category_fant:
            fant_schema = CategoryCreate(title="Фантастика")
            category_fant = create_category(db, category=fant_schema)
        category_progr = get_category_by_title(db, title="Программирование")
        if not category_progr:
            progr_schema = CategoryCreate(title="Программирование")
            category_progr = create_category(db, category=progr_schema)
        book1 = BookCreate(
            title="Дюна", 
            description="Эпическая сага о планете-пустыне Арракис.", 
            price=899.50, 
            category_id=category_fant.id
        )
        create_book(db, book=book1)
        book2 = BookCreate(
            title="Автостопом по Галактике", 
            description="Невероятно смешная и абсурдная история.", 
            price=550.00, 
            category_id=category_fant.id
        )
        create_book(db, book=book2)
        book3 = BookCreate(
            title="Идеальный программист", 
            description="Советы по улучшению навыков программирования.", 
            price=1500.00, 
            category_id=category_progr.id
        )
        create_book(db, book=book3)
        book4 = BookCreate(
            title="Грокаем алгоритмы", 
            description="Визуально понятное введение в алгоритмы.", 
            price=950.99, 
            category_id=category_progr.id
        )
        create_book(db, book=book4)
        db.commit()
    except Exception:
        db.rollback()
    finally:
        db.close()
if __name__ == "__main__":
    init_db_with_data()