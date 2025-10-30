from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from .database import Base


class Company(Base):
    """Company model for multi-tenant testing"""
    __tablename__ = 'companies'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    domain = Column(String, unique=True)

    # Relationships
    products = relationship("Product", back_populates="company")
    orders = relationship("Order", back_populates="company")


class Product(Base):
    """Product model with multi-tenant support"""
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    price = Column(Float)
    stock = Column(Integer)
    category = Column(String, index=True)
    is_active = Column(Boolean, default=True)

    # Multi-tenant field
    company_id = Column(Integer, ForeignKey('companies.id'), index=True)

    # Relationships
    company = relationship("Company", back_populates="products")
    orders = relationship("Order", back_populates="product")


class Order(Base):
    """Order model with filters and multi-tenant support"""
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, index=True)
    quantity = Column(Integer)
    total = Column(Float)
    status = Column(String, index=True)  # pending, completed, cancelled
    created_at = Column(Date, index=True)

    # Foreign keys
    product_id = Column(Integer, ForeignKey('products.id'))
    company_id = Column(Integer, ForeignKey('companies.id'), index=True)

    # Relationships
    product = relationship("Product", back_populates="orders")
    company = relationship("Company", back_populates="orders")


class User(Base):
    """Simple user model without multi-tenant for basic testing"""
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
