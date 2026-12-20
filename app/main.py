from fastapi import FastAPI

from app.routers import health

app = FastAPI(title="healthcare-exp-predictor")

app.include_router(health.router)
