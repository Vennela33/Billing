from fastapi import FastAPI,HTTPException,Request
from app.routes import invoices, payments, customers,auth
from app.database import Base,engine
from app.models import customer_model,payment_model,invoice_model,user
from app.utils.auth import create_token
import time
from fastapi.responses import JSONResponse


Base.metadata.create_all(bind=engine)

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware



@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "status": "error",
            "message": "Internal Server Error",
            "details": str(exc)
        }
    )



app.include_router(auth.router)
app.include_router(customers.router)
app.include_router(invoices.router)
app.include_router(payments.router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
