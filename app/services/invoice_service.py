from app.models.invoice_model import Invoice, InvoiceItems
from app.models.customer_model import Customer
from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import date

def create_invoice(db: Session,data,user):
    
    customer = db.query(Customer).filter(Customer.id == data.customer_id).first()
    
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    if not customer.is_active:
        raise HTTPException(status_code=400, detail="Customer inactive")

    if data.due_date <= date.today():
        raise HTTPException(status_code=400, detail="Due date must be future")

    total_items_amount = sum([item.quantity * item.price for item in data.items])

    total_amount = total_items_amount + data.tax - data.discount

    if total_amount <= 0:
        raise HTTPException(status_code=400, detail="Invalid total amount")

    invoice = Invoice(
        customer_id=data.customer_id,
        tax=data.tax,
        discount=data.discount,
        total_amount=total_amount,
        due_date=data.due_date
    )

    db.add(invoice)
    db.commit()
    db.refresh(invoice)

    for item in data.items:
        db_item = InvoiceItems(
            invoice_id=invoice.id,
            product_name=item.product_name,
            quantity=item.quantity,
            price=item.price
        )
        db.add(db_item)

    db.commit()

    return invoice