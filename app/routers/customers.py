from typing import List

from fastapi import APIRouter, HTTPException, Response

from app.repositories import customer_repo
from app.schemas.customer import Customer, CustomerCreate, CustomerUpdate

router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("", response_model=List[Customer])
def list_customers():
    return customer_repo.load_all()


@router.get("/{customer_id}", response_model=Customer)
def get_customer(customer_id: int):
    customer = customer_repo.get(customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@router.post("", response_model=Customer, status_code=201)
def create_customer(body: CustomerCreate):
    if customer_repo.email_exists(body.email):
        raise HTTPException(status_code=409, detail="Email already exists")
    return customer_repo.create(body.model_dump())


@router.put("/{customer_id}", response_model=Customer)
def update_customer(customer_id: int, body: CustomerUpdate):
    changes = body.model_dump(exclude_unset=True)
    if "email" in changes and customer_repo.email_exists(changes["email"], customer_id):
        raise HTTPException(status_code=409, detail="Email already exists")
    customer = customer_repo.update(customer_id, changes)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@router.delete("/{customer_id}", status_code=204)
def delete_customer(customer_id: int):
    if not customer_repo.delete(customer_id):
        raise HTTPException(status_code=404, detail="Customer not found")
    return Response(status_code=204)
