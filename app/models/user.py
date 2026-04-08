from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String(100), unique=True)
    password = Column(String(200))
    role = Column(String(20))  # admin / customer

    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=True)