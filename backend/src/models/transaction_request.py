from pydantic import BaseModel

class TransactionRequest(BaseModel):
    merchant: str
    category: str
    amt: float
    gender: str
    city_pop: int
    job: str
    unix_time: int
    hour: int
    dayofweek: int
    month: int
    is_weekend: int
    distance: float
    age: int