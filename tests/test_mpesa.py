import os


def test_mpesa_stkpush_mock_mode(client, monkeypatch):
    monkeypatch.setenv("MPESA_MOCK_MODE", "true")
    res = client.post(
        "/mpesa/stkpush",
        json={
            "phone_number": "0712345678",
            "amount": 150,
            "account_reference": "RecipeBook",
            "transaction_desc": "Unlock Recipes",
        },
    )
    assert res.status_code == 201
    data = res.json()
    assert data["phone_number"] == "254712345678"
    assert data["amount"] == 150.0
    assert data["status"] == "pending"
    assert data["checkout_request_id"]


def test_mpesa_callback_completed_and_status(client, monkeypatch):
    monkeypatch.setenv("MPESA_MOCK_MODE", "true")
    stk_res = client.post("/mpesa/stkpush", json={"phone_number": "254700111222", "amount": 250})
    assert stk_res.status_code == 201
    checkout_id = stk_res.json()["checkout_request_id"]

    cb_res = client.post(
        "/mpesa/callback",
        json={
            "Body": {
                "stkCallback": {
                    "CheckoutRequestID": checkout_id,
                    "ResultCode": 0,
                    "ResultDesc": "The service request is processed successfully.",
                    "CallbackMetadata": {"Item": [{"Name": "MpesaReceiptNumber", "Value": "QKR9876543"}]},
                }
            }
        },
    )
    assert cb_res.status_code == 200
    assert cb_res.json()["ResultCode"] == 0

    status_res = client.get(f"/mpesa/payments/{checkout_id}")
    assert status_res.status_code == 200
    payment = status_res.json()
    assert payment["status"] == "completed"
    assert payment["mpesa_receipt_number"] == "QKR9876543"


def test_mpesa_callback_failed(client, monkeypatch):
    monkeypatch.setenv("MPESA_MOCK_MODE", "true")
    stk_res = client.post("/mpesa/stkpush", json={"phone_number": "0799887766", "amount": 50})
    checkout_id = stk_res.json()["checkout_request_id"]

    cb_res = client.post(
        "/mpesa/callback",
        json={"Body": {"stkCallback": {"CheckoutRequestID": checkout_id, "ResultCode": 1032, "ResultDesc": "Request cancelled by user"}}},
    )
    assert cb_res.status_code == 200

    status_res = client.get(f"/mpesa/payments/{checkout_id}")
    assert status_res.status_code == 200
    assert status_res.json()["status"] == "failed"


def test_mpesa_payments_list_and_404(client, monkeypatch):
    monkeypatch.setenv("MPESA_MOCK_MODE", "true")
    client.post("/mpesa/stkpush", json={"phone_number": "0711000111", "amount": 100})
    client.post("/mpesa/stkpush", json={"phone_number": "0722000222", "amount": 200})

    list_res = client.get("/mpesa/payments")
    assert list_res.status_code == 200
    items = list_res.json()
    assert len(items) == 2
    assert {item["phone_number"] for item in items} == {"254711000111", "254722000222"}

    missing_res = client.get("/mpesa/payments/nonexistent_checkout_id")
    assert missing_res.status_code == 404
