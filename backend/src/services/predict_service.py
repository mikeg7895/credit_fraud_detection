import uuid
import json
import asyncio
from utils.redis_client import redis_client
from models.transaction_request import TransactionRequest
from core.settings import settings

async def send_prediction_request(transaction: TransactionRequest) -> int:
    task_id = str(uuid.uuid4())
    request_data = {
        "predict_id": task_id,
        "data": transaction.model_dump()
    }

    redis_client.rpush(settings.QUEUE_NAME, json.dumps(request_data))

    while True:
        pred = redis_client.hget(task_id, "prediction")
        error = redis_client.hget(task_id, "error")

        if pred is not None:
            redis_client.delete(task_id)
            return int(pred)

        if error is not None:
            redis_client.delete(task_id)
            raise Exception(f"Prediction error: {error}")

        await asyncio.sleep(0.5)