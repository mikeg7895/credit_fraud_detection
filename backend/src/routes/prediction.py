from fastapi import APIRouter, HTTPException
from models.transaction_request import TransactionRequest
from services.predict_service import send_prediction_request

router = APIRouter(tags=["Prediction"])

@router.post("/predict", summary="Get fraud prediction for a transaction")
async def predict_transaction(transaction: TransactionRequest):
    try:
        prediction = await send_prediction_request(transaction)
        return {"prediction": prediction}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))