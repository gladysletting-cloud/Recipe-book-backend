import base64
import os
import secrets
from datetime import datetime, timezone
from typing import Any, Dict, List

import httpx
from fastapi import APIRouter, HTTPException, status

from app.database import get_collection, next_id
from app.schemas.mpesa import MpesaSTKRequest, PaymentOut, TipSummaryOut

router = APIRouter(prefix="/mpesa", tags=["M-Pesa"])

def _cfg():
    return {
        "base_url": os.getenv("MPESA_BASE_URL", "https://sandbox.safaricom.co.ke"),
        "consumer_key": os.getenv("MPESA_CONSUMER_KEY", ""),
        "consumer_secret": os.getenv("MPESA_CONSUMER_SECRET", ""),
        "shortcode": os.getenv("MPESA_SHORTCODE", "174379"),
        "passkey": os.getenv("MPESA_PASSKEY", ""),
        "callback_url": os.getenv("MPESA_CALLBACK_URL", ""),
        "mock_mode": os.getenv("MPESA_MOCK_MODE", "true").lower() == "true",
    }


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
    cfg = _cfg()
    auth_raw = f"{cfg['consumer_key']}:{cfg['consumer_secret']}".encode("utf-8")
    encoded = base64.b64encode(auth_raw).decode("utf-8")
    url = f"{cfg['base_url']}/oauth/v1/generate?grant_type=client_credentials"
    res = httpx.get(url, headers={"Authorization": f"Basic {encoded}"}, timeout=15.0)
    if res.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Failed to authenticate with Safaricom Daraja.",
        )
    return res.json()["access_token"]


def _payment_out(payment: dict) -> PaymentOut:
    return PaymentOut(
        id=int(payment["id"]),
        phone_number=payment.get("phone_number", ""),
        amount=float(payment.get("amount", 0)),
        account_reference=payment.get("account_reference", "RecipeBook"),
        checkout_request_id=payment.get("checkout_request_id"),
        mpesa_receipt_number=payment.get("mpesa_receipt_number"),
        status=payment.get("status", "pending"),
        result_desc=payment.get("result_desc"),
    )


@router.post("/stkpush", response_model=PaymentOut, status_code=status.HTTP_201_CREATED)
def initiate_stk_push(payload: MpesaSTKRequest):
    payments = get_collection("payments")
    phone = normalize_kenyan_phone(payload.phone_number)
    amount = max(1, int(round(payload.amount)))

    cfg = _cfg()
    if cfg["mock_mode"] or not (
        cfg["consumer_key"] and cfg["consumer_secret"] and cfg["passkey"] and cfg["callback_url"]
    ):
        checkout_id = f"ws_CO_{datetime.now(timezone.utc).strftime('%d%m%Y%H%M%S')}_{secrets.token_hex(4)}"
        payment = {
            "id": next_id("payments"),
            "user_id": None,
            "recipe_id": None,
            "creator_name": None,
            "phone_number": phone,
            "amount": float(amount),
            "account_reference": payload.account_reference.strip(),
            "transaction_desc": payload.transaction_desc.strip(),
            "checkout_request_id": checkout_id,
            "merchant_request_id": f"mock_{secrets.token_hex(4)}",
            "mpesa_receipt_number": None,
            "status": "pending",
            "result_desc": "Mock STK push initiated.",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        payments.insert_one(payment)
        return _payment_out(payment)

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    password_raw = f"{cfg['shortcode']}{cfg['passkey']}{timestamp}".encode("utf-8")
    password = base64.b64encode(password_raw).decode("utf-8")
    token = get_daraja_access_token()

    body = {
        "BusinessShortCode": cfg["shortcode"],
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": cfg["shortcode"],
        "PhoneNumber": phone,
        "CallBackURL": cfg["callback_url"],
        "AccountReference": payload.account_reference.strip()[:12],
        "TransactionDesc": payload.transaction_desc.strip()[:13],
    }

    url = f"{cfg['base_url']}/mpesa/stkpush/v1/processrequest"
    res = httpx.post(url, json=body, headers={"Authorization": f"Bearer {token}"}, timeout=20.0)
    data = res.json()

    if res.status_code != 200 or str(data.get("ResponseCode")) != "0":
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=data.get("errorMessage") or data.get("ResponseDescription") or "STK push failed.",
        )

    payment = {
        "id": next_id("payments"),
        "user_id": None,
        "recipe_id": None,
        "creator_name": None,
        "phone_number": phone,
        "amount": float(amount),
        "account_reference": payload.account_reference.strip(),
        "transaction_desc": payload.transaction_desc.strip(),
        "checkout_request_id": data.get("CheckoutRequestID"),
        "merchant_request_id": data.get("MerchantRequestID"),
        "mpesa_receipt_number": None,
        "status": "pending",
        "result_desc": data.get("CustomerMessage", "Success. Request accepted for processing"),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    payments.insert_one(payment)
    return _payment_out(payment)


@router.post("/callback")
def mpesa_callback(body: Dict[str, Any]):
    payments = get_collection("payments")
    stk_callback = body.get("Body", {}).get("stkCallback", {})
    checkout_id = stk_callback.get("CheckoutRequestID")
    result_code = stk_callback.get("ResultCode")
    result_desc = stk_callback.get("ResultDesc", "")

    payment = payments.find_one({"checkout_request_id": checkout_id}, {"_id": 0})
    if not payment:
        return {"ResultCode": 0, "ResultDesc": "Accepted"}
    if payment.get("status") == "completed":
        return {"ResultCode": 0, "ResultDesc": "Accepted"}

    update: Dict[str, Any] = {"result_desc": result_desc}
    if str(result_code) == "0":
        update["status"] = "completed"
        items = stk_callback.get("CallbackMetadata", {}).get("Item", [])
        for item in items:
            if item.get("Name") == "MpesaReceiptNumber" and item.get("Value") is not None:
                update["mpesa_receipt_number"] = str(item.get("Value"))
    else:
        update["status"] = "failed"

    payments.update_one({"checkout_request_id": checkout_id}, {"$set": update})
    return {"ResultCode": 0, "ResultDesc": "Accepted"}


@router.get("/payments", response_model=List[PaymentOut])
def list_payments():
    payments = list(get_collection("payments").find({}, {"_id": 0}).sort("id", -1))
    return [_payment_out(p) for p in payments]


@router.get("/payments/{checkout_request_id}", response_model=PaymentOut)
def get_payment_status(checkout_request_id: str):
    payment = get_collection("payments").find_one({"checkout_request_id": checkout_request_id}, {"_id": 0})
    if not payment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment not found.")
    return _payment_out(payment)


@router.get("/tips/{recipe_id}/summary", response_model=TipSummaryOut)
def get_recipe_tip_summary(recipe_id: int):
    payments = get_collection("payments")
    docs = list(payments.find({"recipe_id": recipe_id, "status": "completed"}, {"_id": 0, "amount": 1}))
    total = sum(float(d.get("amount", 0)) for d in docs)
    return TipSummaryOut(recipe_id=recipe_id, total_tips_kes=float(total), completed_count=len(docs))
