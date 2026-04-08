from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services.invoice_service import create_invoice
from app.models.invoice_model import Invoice
from datetime import date
from typing import Optional
from app.schemas.invoice_schema import InvoiceCreate,InvoiceResponse
from app.dependencies import admin_required,verify_token

router = APIRouter(prefix="/api/v1",tags=["Invoices"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/invoices",response_model=InvoiceResponse)
def create(data:InvoiceCreate, db: Session = Depends(get_db),user=Depends(admin_required)):
    return create_invoice(db, data,user)

@router.get("/invoices")
def get_invoices(
    status: Optional[str] = Query(None),
    due_date_before: Optional[date] = Query(None),
    due_date_after: Optional[date] = Query(None),
    db: Session = Depends(get_db),
    page:int=Query(1,ge=1),
    limit:int=Query(10,ge=1)
):
    query = db.query(Invoice)

    if status:
        query = query.filter(Invoice.status.ilike(status))

    if due_date_before:
        query = query.filter(Invoice.due_date < due_date_before)

    if due_date_after:
        query = query.filter(Invoice.due_date > due_date_after)
    total=query.count()
    offset = (page - 1) * limit
    invoices = query.offset(offset).limit(limit).all()
    return {
        "total_records": total,
        "current_page": page,
        "limit": limit,
        "data": invoices
    }

@router.get("/invoices/{invoice_id}",response_model=InvoiceResponse)
def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    return invoice