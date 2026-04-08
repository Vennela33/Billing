from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.user import User
from app.schemas.auth import RegisterSchema, LoginSchema
from app.utils.auth import hash_password, verify_password, create_token
from app.models.customer_model import Customer
router = APIRouter(prefix="/api/v1", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register")
def register(data: RegisterSchema, db: Session = Depends(get_db)):

    if data.role == "customer":
        name=data.email.split("@")[0]
        customer = Customer(name=name,email=data.email)
        db.add(customer)
        db.commit()
        db.refresh(customer)

        user = User(
            email=data.email,
            password=hash_password(data.password),
            role="customer",
            customer_id=customer.id  
        )
    else:
        user = User(
            email=data.email,
            password=hash_password(data.password),
            role="admin"
        )

    db.add(user)
    db.commit()

    return {"msg": "Registered"}


@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()

    if not user or not verify_password(data.password, user.password):
        return {"error": "Invalid credentials"}

    token = create_token({
        "id": user.id,
        "role": user.role,
        "customer_id": user.customer_id
    })

    return {"access_token": token,"role":user.role}