from sqlalchemy import Column, String, Integer, Float, ForeignKey, Date
from sqlalchemy.orm import relationship
from app.database import Base

class Invoice(Base):
    __tablename__="invoices"

    id=Column(Integer, primary_key=True,index=True)
    customer_id=Column(Integer,ForeignKey("customers.id"))
    amount=Column(Float)
    tax=Column(Float)
    discount=Column(Float)
    total_amount=Column(Float)
    due_date=Column(Date)
    status=Column(String,default="Pending")
    customer=relationship("Customer", back_populates="invoices")
    items=relationship("InvoiceItems",back_populates="invoice")


class InvoiceItems(Base):
    __tablename__="invoice_items"

    id=Column(Integer,primary_key=True)
    invoice_id=Column(Integer,ForeignKey("invoices.id"))
    product_name=Column(String)
    quantity=Column(Integer)
    price=Column(Float)
    invoice=relationship("Invoice",back_populates="items")
