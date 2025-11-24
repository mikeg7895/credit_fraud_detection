from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Credit Fraud API"
    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    QUEUE_NAME: str = "credit_fraud_queue"

    class Config:
        env_file = ".env"

settings = Settings()
