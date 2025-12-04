from sqlalchemy.orm import Session
from .models import Category, Book
from decimal import Decimal
from typing import List
def create_category(db: Session, title: str) -> Category:
    db_category = Category(title=title)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category
def get_category_by_title(db: Session, title: str) -> Category | None:
    return db.query(Category).filter(Category.title == title).first()
def get_categories(db: Session) -> List[Category]:
    return db.query(Category).all()
def create_book(
    db: Session, 
    category_id: int, 
    title: str, 
    description: str, 
    price: Decimal, 
    url: str = ""
) -> Book:
    db_book = Book(
        category_id=category_id,
        title=title,
        description=description,
        price=price,
        url=url
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book
def get_all_books(db: Session) -> List[Book]:
    return db.query(Book).all()