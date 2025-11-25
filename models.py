from sqlalchemy.orm import DeclarativeBase, mapped_column, relationship
from sqlalchemy import (
    String,
    DECIMAL,
    Integer,
    DateTime,
    ForeignKey,
    PrimaryKeyConstraint,
)

from datetime import datetime, timezone


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"

    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    price = mapped_column(DECIMAL(10, 2))
    inventory = mapped_column(Integer, default=0)

    category_id = mapped_column(Integer, ForeignKey("category.id"))
    category = relationship("Category", back_populates="product")

    order = relationship("Order", back_populates="product")


class Category(Base):
    __tablename__ = "category"

    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String, unique=True)

    product = relationship("Product", back_populates="category")


class Customer(Base):
    __tablename__ = "customer"

    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    phone = mapped_column(String)

    order = relationship("Order", back_populates="customer")


class Order(Base):
    __tablename__ = "order"
    __table_args__ = (PrimaryKeyConstraint("customer_id", "product_id"),)

    product_id = mapped_column(Integer, ForeignKey("product.id"))

    product = relationship("Product", back_populates="order")

    customer_id = mapped_column(Integer, ForeignKey("customer.id"))
    customer = relationship("Customer", back_populates="order")

    # customer = mapped_column(Integer, ForeignKey("customer.id"))
    price = mapped_column((DECIMAL(10, 2)))

    created = mapped_column(DateTime(), default=lambda: datetime.now(timezone.utc))
