from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.customer_model import Customer
from app.schemas import customer_schema
from app.services import customer_service
from app.dependencies import admin_required,verify_token


router = APIRouter(prefix="/api/v1",tags=["Customers"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(data:customer_schema.CustomerCreate,db:Session=Depends(get_db),user=Depends(admin_required)):
    return customer_service.create_customer(db,data,user)

@router.get("/customers/{customer_id}/invoices")
def get_customer_invoices(customer_id: int, db: Session = Depends(get_db)):

    customer = db.query(Customer).filter(Customer.id == customer_id).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    if not customer.is_active:
        raise HTTPException(status_code=400, detail="Customer is inactive")

    return customer.invoices