from pydantic import BaseModel, Field
from typing import Literal

class PaymentCreate(BaseModel):
    amount: float = Field(..., gt=0)   
    
    payment_method: str
class PaymentUpdate(BaseModel):
    status:str|None=None
class PaymentResponse(BaseModel):
    id: int
    invoice_id: int
    amount: float
    payment_method: str
    status: str

    class Config:
        from_attributes = True