from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from app.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    recipe_id = Column(Integer, nullable=True, index=True)
    creator_name = Column(String(120), nullable=True)
    phone_number = Column(String(20), nullable=False)
    amount = Column(Float, nullable=False)
    account_reference = Column(String(100), nullable=False, default="RecipeBook")
    transaction_desc = Column(String(200), nullable=False, default="Recipe Book Payment")
    checkout_request_id = Column(String(120), unique=True, index=True, nullable=True)
    merchant_request_id = Column(String(120), nullable=True)
    mpesa_receipt_number = Column(String(120), nullable=True)
    status = Column(String(30), nullable=False, default="pending")
    result_desc = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)