from app.models.customer_model import Customer
from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

def create_customer(db, data,user):

    existing_email = db.query(Customer).filter(Customer.email == data.email).first()

    if existing_email:
        raise HTTPException(status_code=400, detail="Email already exists")

    customer = Customer(**data.dict())

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer


def get_customer(db:Session,customer_id:int):
    customer=db.query(Customer).filter(Customer.id==customer.id).first()
    if not customer:
        raise HTTPException(status_code=400,detail="Customer not found")
    return customer

def get_customers(db, is_active=None,page:int=1,limit:int=10):
    query=db.query(Customer)
    if is_active is not None:
        query=query.filter(Customer.is_active==is_active)
    offset=(page-1)*limit
    return query.offset(offset).limit(limit).all()


def update_customer(db:Session,customer_id:int,data):
    customer=get_customer(db,customer_id)
    if not customer:
        raise HTTPException(status_code=404,detail="Customer not found")
    customer.name=data.name
    customer.is_active=data.is_active

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400,detail="Email already exists")
    db. refresh(customer)
    return customer


def update_customers(db, customer_id,data):
    customer=db.query(Customer).filter(Customer.id==customer.id).first()
    if not customer:
        raise HTTPException(status_code=404,detail="Customer not found")
    update_data=data.dict(exclude_unset=True)
    for key,value in update_data.items():
        setattr(customer,key,value)
    db.commit()
    db.refresh(customer)
    return customer


def paginate(query, page, limit):
    total = query.count()
    offset = (page - 1) * limit
    data = query.offset(offset).limit(limit).all()

    return {
        "total_records": total,
        "current_page": page,
        "limit": limit,
        "data": data
    }