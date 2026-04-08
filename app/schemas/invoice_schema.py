from pydantic import BaseModel, Field
from datetime import date
from typing import List

class InvoiceItemCreate(BaseModel):
    product_name: str
    quantity: int
    price: float

class InvoiceCreate(BaseModel):
    customer_id: int
    tax: float = 0
    discount: float = 0
    due_date: date
    items: list[InvoiceItemCreate]


class InvoiceItemResponse(BaseModel):
    product_name: str
    quantity: int
    price: float

    class Config:
        from_attributes = True


class InvoiceResponse(BaseModel):
    id: int
    customer_id: int
    total_amount: float
    tax: float
    discount: float
    due_date: date
    status: str

    items: List[InvoiceItemResponse]

    class Config:
        from_attributes = True