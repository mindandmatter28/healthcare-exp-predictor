import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "customers.json"


def load_all():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_all(customers):
    with open(DATA_FILE, "w") as f:
        json.dump(customers, f, indent=2)


def get(customer_id):
    for customer in load_all():
        if customer["id"] == customer_id:
            return customer
    return None


def email_exists(email, ignore_id=None):
    for customer in load_all():
        if customer["email"] == email and customer["id"] != ignore_id:
            return True
    return False


def create(data):
    customers = load_all()
    next_id = 1
    for customer in customers:
        if customer["id"] >= next_id:
            next_id = customer["id"] + 1
    new_customer = {"id": next_id}
    new_customer.update(data)
    customers.append(new_customer)
    save_all(customers)
    return new_customer


def update(customer_id, changes):
    customers = load_all()
    for customer in customers:
        if customer["id"] == customer_id:
            customer.update(changes)
            save_all(customers)
            return customer
    return None


def delete(customer_id):
    customers = load_all()
    for customer in customers:
        if customer["id"] == customer_id:
            customers.remove(customer)
            save_all(customers)
            return True
    return False
