import sys
import os
from decimal import Decimal
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.db.db import create_db_and_tables, SessionLocal
from app.db.crud import create_category, create_book, get_category_by_title
def init_db():
    print("Инициализация базы данных...")
    create_db_and_tables()
    print("Таблицы созданы/обновлены успешно.")

    db = SessionLocal()

    try:
        print("\nСоздание/проверка категорий...")
        category_fant = get_category_by_title(db, title="Фантастика")
        if not category_fant:
            category_fant = create_category(db, title="Фантастика")
            print(f"-> Создана: {category_fant}")
        else:
            print(f"-> Найдена: {category_fant}")
        category_progr = get_category_by_title(db, title="Программирование")
        if not category_progr:
            category_progr = create_category(db, title="Программирование")
            print(f"-> Создана: {category_progr}")
        else:
            print(f"-> Найдена: {category_progr}")
        print("\nДобавление книг (если книги уже есть, они будут дублироваться)...")
        create_book(
            db, category_fant.id, title="Дюна", 
            description="Эпическая сага о планете-пустыне Арракис.", 
            price=Decimal("899.50")
        )
        create_book(
            db, category_fant.id, title="Автостопом по Галактике", 
            description="Невероятно смешная и абсурдная история.", 
            price=Decimal("550.00")
        )
        create_book(
            db, category_fant.id, title="Основание", 
            description="История падения галактической империи.", 
            price=Decimal("1200.75")
        )
        create_book(
            db, category_progr.id, title="Идеальный программист", 
            description="Советы по улучшению навыков программирования.", 
            price=Decimal("1500.00")
        )
        create_book(
            db, category_progr.id, title="Грокаем алгоритмы", 
            description="Визуально понятное введение в алгоритмы.", 
            price=Decimal("950.99")
        )
        db.commit()
        print("Начальные данные (категории и книги) добавлены успешно.")
    except Exception as e:
        db.rollback()
        print(f"\nПроизошла КРИТИЧЕСКАЯ ошибка при инициализации БД: {e}")
    finally:
        db.close()
if __name__ == "__main__":
    init_db()