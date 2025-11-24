from pydantic import BaseModel, Field
from typing import Optional

class Transaction(BaseModel):
    merchant: str
    category: str
    amt: float
    gender: Optional[str] = Field(default=None)
    city_pop: int
    job: Optional[str] = Field(default=None)
    unix_time: int
    hour: int
    dayofweek: int
    month: int
    is_weekend: int = Field(ge=0, le=1)
    distance: float
    age: int
