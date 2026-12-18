import base64
import os
import secrets
from datetime import datetime
from typing import Any, Dict, List
import httpx
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.mpesa import MpesaSTKRequest, PaymentOut, TipSummaryOut
from app.schemas.mpesa import MpesaSTKRequest, PaymentOut
from app.models.mpesa import Payment

router = APIRouter(prefix="/mpesa", tags=["M-Pesa"])

MPESA_BASE_URL = os.getenv("MPESA_BASE_URL", "https://sandbox.safaricom.co.ke")
MPESA_CONSUMER_KEY = os.getenv("MPESA_CONSUMER_KEY", "")
MPESA_CONSUMER_SECRET = os.getenv("MPESA_CONSUMER_SECRET", "")
MPESA_SHORTCODE = os.getenv("MPESA_SHORTCODE", "174379")
MPESA_PASSKEY = os.getenv("MPESA_PASSKEY", "")
MPESA_CALLBACK_URL = os.getenv("MPESA_CALLBACK_URL", "")
MPESA_MOCK_MODE = os.getenv("MPESA_MOCK_MODE", "true").lower() == "true"


def normalize_kenyan_phone(raw_phone: str) -> str:
    digits = "".join(ch for ch in raw_phone if ch.isdigit())
    if digits.startswith("0") and len(digits) == 10:
        return "254" + digits[1:]
    if digits.startswith("7") and len(digits) == 9:
        return "254" + digits
    if digits.startswith("1") and len(digits) == 9:
        return "254" + digits
    if digits.startswith("254") and len(digits) == 12:
        return digits
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Invalid Kenyan phone number. Use 2547XXXXXXXX or 07XXXXXXXX.",
    )


def get_daraja_access_token() -> str:
    auth_raw = f"{MPESA_CONSUMER_KEY}:{MPESA_CONSUMER_SECRET}".encode("utf-8")
    encoded = base64.b64encode(auth_raw).decode("utf-8")
    url = f"{MPESA_BASE_URL}/oauth/v1/generate?grant_type=client_credentials"
    res = httpx.get(url, headers={"Authorization": f"Basic {encoded}"}, timeout=15.0)
    if res.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Failed to authenticate with Safaricom Daraja.",
        )
    return res.json()["access_token"]


@router.post("/stkpush", response_model=PaymentOut, status_code=status.HTTP_201_CREATED)
def initiate_stk_push(payload: MpesaSTKRequest, db: Session = Depends(get_db)):
    phone = normalize_kenyan_phone(payload.phone_number)
    amount = max(1, int(round(payload.amount)))

    if MPESA_MOCK_MODE or not (
        MPESA_CONSUMER_KEY
        and MPESA_CONSUMER_SECRET
        and MPESA_PASSKEY
        and MPESA_CALLBACK_URL
    ):
        checkout_id = f"ws_CO_{datetime.utcnow().strftime('%d%m%Y%H%M%S')}_{secrets.token_hex(4)}"
        payment = Payment(
            phone_number=phone,
            amount=float(amount),
            account_reference=payload.account_reference.strip(),
            transaction_desc=payload.transaction_desc.strip(),
            checkout_request_id=checkout_id,
            merchant_request_id=f"mock_{secrets.token_hex(4)}",
            status="pending",
            result_desc="Mock STK push initiated.",
        )
        db.add(payment)
        db.commit()
        db.refresh(payment)
        return payment

    timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    password_raw = f"{MPESA_SHORTCODE}{MPESA_PASSKEY}{timestamp}".encode("utf-8")
    password = base64.b64encode(password_raw).decode("utf-8")
    token = get_daraja_access_token()

    body = {
        "BusinessShortCode": MPESA_SHORTCODE,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": MPESA_SHORTCODE,
        "PhoneNumber": phone,
        "CallBackURL": MPESA_CALLBACK_URL,
        "AccountReference": payload.account_reference.strip()[:12],
        "TransactionDesc": payload.transaction_desc.strip()[:13],
    }

    url = f"{MPESA_BASE_URL}/mpesa/stkpush/v1/processrequest"
    res = httpx.post(url, json=body, headers={"Authorization": f"Bearer {token}"}, timeout=20.0)
    data = res.json()

    if res.status_code != 200 or str(data.get("ResponseCode")) != "0":
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=data.get("errorMessage") or data.get("ResponseDescription") or "STK push failed.",
        )

    payment = Payment(
        phone_number=phone,
        amount=float(amount),
        account_reference=payload.account_reference.strip(),
        transaction_desc=payload.transaction_desc.strip(),
        checkout_request_id=data.get("CheckoutRequestID"),
        merchant_request_id=data.get("MerchantRequestID"),
        status="pending",
        result_desc=data.get("CustomerMessage", "Success. Request accepted for processing"),
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment


@router.post("/callback")
def mpesa_callback(body: Dict[str, Any], db: Session = Depends(get_db)):
    stk_callback = body.get("Body", {}).get("stkCallback", {})
    checkout_id = stk_callback.get("CheckoutRequestID")
    result_code = stk_callback.get("ResultCode")
    result_desc = stk_callback.get("ResultDesc", "")

    payment = db.query(Payment).filter(Payment.checkout_request_id == checkout_id).first()
    if not payment:
        return {"ResultCode": 0, "ResultDesc": "Accepted"}

    if payment.status == "completed":
        return {"ResultCode": 0, "ResultDesc": "Accepted"}

    if str(result_code) == "0":
        payment.status = "completed"
        items = stk_callback.get("CallbackMetadata", {}).get("Item", [])
        for item in items:
            if item.get("Name") == "MpesaReceiptNumber" and item.get("Value") is not None:
                payment.mpesa_receipt_number = str(item.get("Value"))
    else:
        payment.status = "failed"

    payment.result_desc = result_desc
    db.commit()
    return {"ResultCode": 0, "ResultDesc": "Accepted"}


@router.get("/payments", response_model=List[PaymentOut])
def list_payments(db: Session = Depends(get_db)):
    return db.query(Payment).order_by(Payment.id.desc()).all()


@router.get("/payments/{checkout_request_id}", response_model=PaymentOut)
def get_payment_status(checkout_request_id: str, db: Session = Depends(get_db)):
    payment = db.query(Payment).filter(Payment.checkout_request_id == checkout_request_id).first()
    if not payment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment not found.")
    return payment

@router.get("/tips/{recipe_id}/summary", response_model=TipSummaryOut)
def get_recipe_tip_summary(recipe_id: int, db: Session = Depends(get_db)):
    total, count = (
        db.query(
            func.coalesce(func.sum(Payment.amount), 0.0),
            func.count(Payment.id),
        )
        .filter(Payment.recipe_id == recipe_id, Payment.status == "completed")
        .one()
    )
    return TipSummaryOut(
        recipe_id=recipe_id,
        total_tips_kes=float(total),
        completed_count=int(count),
    )
