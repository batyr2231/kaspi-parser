# app/models.py
from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, Text
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    kaspi_id = Column(String, unique=True)
    url = Column(Text)
    title = Column(String)
    category = Column(String)
    min_price = Column(Float)
    max_price = Column(Float)
    rating = Column(Float)
    reviews_count = Column(Integer)
    seller_count = Column(Integer)
    images = Column(JSON)
    specifications = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Product: {self.title}>"