from fastapi import FastAPI
from routes import prediction

app = FastAPI(title="Credit Fraud Detection API")

app.include_router(prediction.router, prefix="/api/v1")