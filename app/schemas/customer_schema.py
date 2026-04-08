from pydantic import BaseModel, EmailStr

class CustomerCreate(BaseModel):
    name: str
    email: EmailStr  
    is_active:bool 

class CustomerUpdate(BaseModel):
    name:str| None =  None
    email:EmailStr | None = None
    is_active: bool |None=  None

class CustomerResponse(BaseModel):
    id:int
    is_active:bool
    class Config:
        from_attributes=True

