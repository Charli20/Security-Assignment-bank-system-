from fastapi import HTTPException

from backend.database.connection import SessionLocal

from backend.database.models import (
    Account,
    Customer,
    AuditLog
)

from backend.accounts.validation import (
    validate_account_number,
    validate_account_type,
    validate_balance
)

import random




# ==========================================
# Generate Account Number
# ==========================================

def generate_account_number():

    return str(
        random.randint(
            10000000,
            99999999
        )
    )




# ==========================================
# Create Account
# ==========================================

def create_account(

    customer_id:int,

    account_type:str,

    balance

):


    validate_account_type(
        account_type
    )

    validate_balance(
        balance
    )


    db = SessionLocal()


    try:


        customer = db.query(
            Customer
        ).filter(

            Customer.id == customer_id

        ).first()



        if not customer:


            raise HTTPException(

                status_code=404,

                detail="Customer not found"

            )



        account_number = generate_account_number()



        account = Account(

            customer_id=customer_id,

            account_number=account_number,

            account_type=account_type.upper(),

            balance=balance,

            currency="LKR",

            status="ACTIVE"

        )



        db.add(account)

        db.commit()

        db.refresh(account)



        # Audit

        audit = AuditLog(

            action="ACCOUNT_CREATED",

            username=customer.username

        )


        db.add(audit)

        db.commit()



        return {


            "message":
            "Account created successfully",


            "account_id":
            account.id,


            "account_number":
            account.account_number


        }



    finally:

        db.close()






# ==========================================
# Get Account Details
# ==========================================

def get_account(

    account_id:int,

    customer_id:int

):


    db = SessionLocal()


    try:


        account = db.query(
            Account
        ).filter(

            Account.id == account_id,

            Account.customer_id == customer_id

        ).first()



        if not account:

            raise HTTPException(

                status_code=404,

                detail="Account not found"

            )


        return account



    finally:

        db.close()






# ==========================================
# Balance
# ==========================================

def get_balance(

    account_id:int,

    customer_id:int

):


    account = get_account(

        account_id,

        customer_id

    )


    return {


        "account_number":
        account.account_number,


        "balance":
        float(account.balance),


        "currency":
        account.currency

    }







# ==========================================
# Close Account
# ==========================================

def close_account(

    account_id:int,

    customer_id:int

):


    db = SessionLocal()


    try:


        account = db.query(
            Account
        ).filter(

            Account.id == account_id,

            Account.customer_id == customer_id

        ).first()



        if not account:


            raise HTTPException(

                status_code=404,

                detail="Account not found"

            )



        account.status="CLOSED"



        db.commit()



        return {


            "message":
            "Account closed successfully"

        }



    finally:

        db.close()