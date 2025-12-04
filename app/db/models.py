from typing import List, Optional
from sqlalchemy import ForeignKey, String, Text, Numeric
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from decimal import Decimal
class Base(DeclarativeBase):
    pass
class Category(Base):
    __tablename__ = 'categories'
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), unique=True)
    books: Mapped[List["Book"]] = relationship(back_populates="category_rel", cascade="all, delete-orphan")
    def __repr__(self) -> str:
        return f"Category(id={self.id}, title='{self.title}')"
class Book(Base):
    __tablename__ = 'books'
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[Optional[str]] = mapped_column(Text)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    url: Mapped[Optional[str]] = mapped_column(String(255), default="")
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    category_rel: Mapped["Category"] = relationship(back_populates="books")
    def __repr__(self) -> str:
        return f"Book(id={self.id}, title='{self.title}', price={self.price})"