from typing import Optional

from pydantic import BaseModel


class CustomerCreate(BaseModel):
    name: str
    email: str
    age: int
    smoker: bool
    region: str


class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None
    smoker: Optional[bool] = None
    region: Optional[str] = None


class Customer(CustomerCreate):
    id: int
