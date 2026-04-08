from sqlalchemy import Column, String, Integer, Float, ForeignKey 
from app.database import Base


class Payment(Base):
    __tablename__="payments"

    id=Column(Integer, primary_key=True)
    invoice_id=Column(Integer, ForeignKey("invoices.id"))
    amount=Column(Float)
    payment_method=Column(String)
    status=Column(String)