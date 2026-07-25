from backend.fraud_detection.fraud_engine import FraudEngine


# ---------------------------------------
# Create Fraud Engine
# ---------------------------------------

fraud_engine = FraudEngine()


def run_test(title, transaction):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    print("\nTransaction:")
    print(transaction)

    result = fraud_engine.check_transaction(transaction)

    print("\nFraud Detection Result:")
    print(f"Blocked        : {result['blocked']}")
    print(f"Risk Score     : {result['risk_score']}")
    print(f"Risk Level     : {result['risk_level']}")
    print(f"Rule Matches   : {result['rule_matches']}")
    print(f"Anomaly Result : {result['anomaly_result']}")


# ======================================================
# TEST 1
# NORMAL TRANSACTION
# ======================================================

normal_transaction = {
    "transaction_id": "TXN001",
    "sender_account": "100000000001",
    "receiver_account": "100000000002",
    "receiver_bank": None,
    "amount": 5000,
    "currency": "LKR",
    "transaction_type": "TRANSFER",
    "country": "SRI_LANKA",
    "transaction_count": 1
}

run_test("TEST 1 - NORMAL TRANSACTION", normal_transaction)


# ======================================================
# TEST 2
# LARGE AMOUNT
# ======================================================

large_transaction = {
    "transaction_id": "TXN002",
    "sender_account": "100000000001",
    "receiver_account": "100000000002",
    "receiver_bank": None,
    "amount": 700000,
    "currency": "LKR",
    "transaction_type": "TRANSFER",
    "country": "SRI_LANKA",
    "transaction_count": 1
}

run_test("TEST 2 - LARGE AMOUNT FRAUD", large_transaction)


# ======================================================
# TEST 3
# HIGH RISK COUNTRY
# ======================================================

country_transaction = {
    "transaction_id": "TXN003",
    "sender_account": "100000000001",
    "receiver_account": "100000000002",
    "receiver_bank": None,
    "amount": 10000,
    "currency": "LKR",
    "transaction_type": "TRANSFER",
    "country": "HIGH_RISK",
    "transaction_count": 1
}

run_test("TEST 3 - SUSPICIOUS COUNTRY", country_transaction)


# ======================================================
# TEST 4
# HIGH FREQUENCY
# ======================================================

frequency_transaction = {
    "transaction_id": "TXN004",
    "sender_account": "100000000001",
    "receiver_account": "100000000002",
    "receiver_bank": None,
    "amount": 25000,
    "currency": "LKR",
    "transaction_type": "TRANSFER",
    "country": "SRI_LANKA",
    "transaction_count": 8
}

run_test("TEST 4 - HIGH TRANSACTION FREQUENCY", frequency_transaction)


# ======================================================
# TEST 5
# MULTIPLE FRAUD RULES
# ======================================================

multiple_fraud = {
    "transaction_id": "TXN005",
    "sender_account": "100000000003",
    "receiver_account": "999999999999",
    "receiver_bank": "BANK001",
    "amount": 900000,
    "currency": "USD",
    "transaction_type": "EXTERNAL_TRANSFER",
    "country": "HIGH_RISK",
    "transaction_count": 10
}

run_test("TEST 5 - MULTIPLE FRAUD CONDITIONS", multiple_fraud)