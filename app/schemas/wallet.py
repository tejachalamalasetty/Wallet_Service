from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class WalletCreate(BaseModel):
    user_id: str = Field(..., min_length=1, max_length=100)


class WalletResponse(BaseModel):
    id: int
    user_id: str
    balance: Decimal
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AmountRequest(BaseModel):
    amount: Decimal = Field(..., gt=0)