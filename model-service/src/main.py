import json
import logging
from settings import REDIS_QUEUE
from config.redis import get_redis_client
from config.schema import Transaction
from service.model_service import predict

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

def main():
    redis = get_redis_client()
    logger.info("Model service is running and waiting for requests...")
    
    while True:
        _, raw_data = redis.blpop(REDIS_QUEUE)
        uuid = None
        try:
            logger.debug(f"Received raw data: {raw_data}")
            request = json.loads(raw_data)
            uuid = request.get("predict_id")
            data = request.get("data")

            if uuid is None or data is None:
                raise ValueError("Invalid request: 'predict_id' or 'data' missing.")

            logger.info(f"Processing prediction for UUID: {uuid}")
            transaction = Transaction(**data)
            prediction = predict(transaction)
            logger.info(f"Prediction: {prediction} for UUID: {uuid}")
            redis.hset(uuid, "prediction", int(prediction))
            logger.info(f"Response sent to Redis hash: {uuid}")
        except Exception as e:
            logger.error(f"Error processing request: {e}", exc_info=True)
            if uuid:
                redis.hset(uuid, "error", str(e))
                logger.info(f"Error saved to Redis hash: {uuid}")


if __name__ == "__main__":
    logger.info("Starting model service...")
    main()
    