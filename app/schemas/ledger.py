from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class LedgerResponse(BaseModel):
    id: int
    wallet_id: int
    transaction_type: str
    amount: Decimal
    balance_after: Decimal
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)