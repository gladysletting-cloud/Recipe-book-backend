from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class MpesaSTKRequest(BaseModel):
    phone_number: str = Field(..., min_length=9, max_length=15)
    amount: float = Field(..., gt=0)
    account_reference: str = "RecipeBook"
    transaction_desc: str = "Recipe Book Payment"


class PaymentOut(BaseModel):
    id: int
    phone_number: str
    amount: float
    account_reference: str
    checkout_request_id: Optional[str] = None
    mpesa_receipt_number: Optional[str] = None
    status: str
    result_desc: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class TipSummaryOut(BaseModel):
    recipe_id: int
    total_tips_kes: float
    completed_count: int