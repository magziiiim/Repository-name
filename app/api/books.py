from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import schemas
from ..db import crud, db

router = APIRouter(
    prefix="/books",
    tags=["Books"],
)

get_db = db.get_db

def validate_category_exists(db: Session, category_id: int):
    category = crud.get_category(db, category_id=category_id)
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Category with id {category_id} does not exist. Cannot create/update book.",
        )

@router.post(
    "/",
    response_model=schemas.Book,
    status_code=status.HTTP_201_CREATED,
)
def create_book_route(book: schemas.BookCreate, db: Session = Depends(get_db)):
    validate_category_exists(db, book.category_id)
    return crud.create_book(db=db, book=book)

@router.get("/", response_model=List[schemas.Book])
def read_books_route(
    category_id: Optional[int] = Query(None),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    books = crud.get_books(db, category_id=category_id, skip=skip, limit=limit)
    return books

@router.get("/{book_id}", response_model=schemas.Book)
def read_book_route(book_id: int, db: Session = Depends(get_db)):
    db_book = crud.get_book(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return db_book

@router.put("/{book_id}", response_model=schemas.Book)
def update_book_route(book_id: int, book: schemas.BookUpdate, db: Session = Depends(get_db)):
    if book.category_id is not None:
        validate_category_exists(db, book.category_id)
    db_book = crud.update_book(db, book_id=book_id, book=book)
    if db_book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return db_book

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book_route(book_id: int, db: Session = Depends(get_db)):
    if not crud.delete_book(db, book_id=book_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return