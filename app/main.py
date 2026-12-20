from fastapi import FastAPI

from app.routers import customers, health

app = FastAPI(title="healthcare-exp-predictor")

app.include_router(health.router)
app.include_router(customers.router)
