from fastapi import HTTPException
from decimal import Decimal
import re



# ==========================================
# Account Number Validation
# ==========================================

def validate_account_number(
    account_number:str
):


    if not account_number:

        raise HTTPException(
            status_code=400,
            detail="Account number required"
        )


    if not re.match(
        "^[0-9]+$",
        account_number
    ):

        raise HTTPException(
            status_code=400,
            detail="Account number must contain numbers only"
        )


    if len(account_number) < 8:

        raise HTTPException(
            status_code=400,
            detail="Invalid account number"
        )


    return True



# ==========================================
# Account Type Validation
# ==========================================

def validate_account_type(
    account_type:str
):


    allowed_types = [

        "SAVINGS",

        "CURRENT",
        "CHECKING"

    ]


    if account_type.upper() not in allowed_types:


        raise HTTPException(

            status_code=400,

            detail="Invalid account type"

        )


    return True




# ==========================================
# Initial Balance Validation
# ==========================================

def validate_balance(
    balance
):


    balance = Decimal(balance)



    if balance < 0:

        raise HTTPException(

            status_code=400,

            detail="Balance cannot be negative"

        )


    return True