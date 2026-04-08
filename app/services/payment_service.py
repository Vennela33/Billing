from fastapi import HTTPException, BackgroundTasks
from app.models.payment_model import Payment
from app.models.invoice_model import Invoice
from app.models.customer_model import Customer
from app.utils.email import send_email


'''def make_payment(db, invoice_id, data, user):

    # ✅ correct usage
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()

    if not invoice:
        raise HTTPException(404, "Invoice not found")

    # validate amount
    if data.amount != invoice.total_amount:
        raise HTTPException(400, "Amount mismatch")

    payment = Payment(
        invoice_id=invoice_id,
        amount=data.amount,
        payment_method=data.payment_method,
        status="Success"
    )

    invoice.status = "Paid"

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment'''
def make_payment(db,invoice_id,data, background_tasks:BackgroundTasks):

    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()

    if not invoice:
        raise HTTPException(404, "Invoice not found")

    if invoice.status == "Paid":
        raise HTTPException(400, "Already paid")

    if data.amount != invoice.total_amount:
        raise HTTPException(400, "Amount mismatch")

    existing_payment = db.query(Payment).filter(Payment.invoice_id == invoice_id).first()

    if existing_payment:
        raise HTTPException(400, "Duplicate payment")

    payment = Payment(
        invoice_id=invoice_id,
        amount=data.amount,
        payment_method=data.payment_method,
        status="Success"
    )

    invoice.status = "Paid"

    db.add(payment)
    db.commit()
    db.refresh(payment)

    customer=db.query(Customer).filter(Customer.id==invoice.customer_id).first()
    background_tasks.add_task(send_email,customer.email,payment.amount)

    return payment