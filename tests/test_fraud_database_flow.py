from backend.database.connection import SessionLocal
from backend.database.models import Transaction, FraudAlert

from backend.fraud_detection.fraud_engine import FraudEngine


db = SessionLocal()

fraud_engine = FraudEngine()


print("==============================")
print("FRAUD DATABASE TEST")
print("==============================")


# ==============================
# 1. CREATE SUSPICIOUS TRANSACTION
# ==============================

transaction_data = {

    "transaction_id": "TX_FRAUD_001",

    "sender_account": "ACC1001",

    "receiver_account": "ACC9999",

    "receiver_bank": "BANK001",

    "amount": 900000,

    "currency": "LKR",

    "transaction_type": "TRANSFER",

    "country": "HIGH_RISK",

    "transaction_count": 10
}



print("\nTransaction Input")
print(transaction_data)



# ==============================
# 2. RUN FRAUD DETECTION
# ==============================


fraud_result = fraud_engine.check_transaction(
    transaction_data
)



print("\nFraud Detection Result")
print(fraud_result)



# ==============================
# 3. SAVE TRANSACTION
# ==============================


transaction = Transaction(

    transaction_id=
    transaction_data["transaction_id"],

    sender_account=
    transaction_data["sender_account"],

    receiver_account=
    transaction_data["receiver_account"],

    receiver_bank=
    transaction_data["receiver_bank"],

    amount=
    transaction_data["amount"],

    currency=
    transaction_data["currency"],

    transaction_type=
    transaction_data["transaction_type"],

    status=
    "BLOCKED" if fraud_result["blocked"] else "SUCCESS"

)



db.add(transaction)

db.commit()

db.refresh(transaction)



print("\nTransaction Saved")



# ==============================
# 4. SAVE FRAUD ALERT
# ==============================


if fraud_result["blocked"]:


    fraud_alert = FraudAlert(

        transaction_id=
        transaction.id,

        risk_score=
        fraud_result["risk_score"],

        risk_level=
        fraud_result["risk_level"],

        reason=
        str(fraud_result["rule_matches"]),


        action_taken=
        "TRANSACTION BLOCKED"

    )


    db.add(fraud_alert)

    db.commit()



    print("\nFraud Alert Saved")



else:

    print("\nNo Fraud Alert Created")




# ==============================
# 5. CHECK DATABASE
# ==============================


alerts = db.query(
    FraudAlert
).all()



print("\nFraud Alert Database Records")

for alert in alerts:

    print("--------------------")

    print("Transaction ID:",
          alert.transaction_id)

    print("Risk Score:",
          alert.risk_score)

    print("Risk Level:",
          alert.risk_level)

    print("Reason:",
          alert.reason)

    print("Action:",
          alert.action_taken)



db.close()


print("\nSYSTEM TEST COMPLETE")