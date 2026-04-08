from fastapi import APIRouter, Depends, HTTPException, Query,BackgroundTasks
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services.payment_service import make_payment
from app.schemas.payment_schema import PaymentCreate
from app.models.payment_model import Payment
from typing import Optional
from app.dependencies import customer_required
from app import dependencies

router = APIRouter(prefix="/api/v1",tags=["Payment"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/payments/pay/{invoice_id}",dependencies=[Depends(customer_required)])
def pay(
    invoice_id: int,
    data: PaymentCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    user=Depends(customer_required)
):
    return make_payment(db, invoice_id, data, background_tasks) 

@router.get("/payments/{payment_id}")
def get_payments(
    method: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    page:int=Query(1,ge=1),
    limit:int=Query(10,le=100)
):
    query = db.query(Payment)
    if method:
        query = query.filter(Payment.payment_method.ilike(method))
    if status:
        query = query.filter(Payment.status.ilike(status))
    total=query.count()
    offset=(page-1)*limit
    payments=query.offset(offset).limit(limit).all()
    return {
        "total_records":total,
        "current_page":page,
        "limit":limit,
        "data":payments
    }

