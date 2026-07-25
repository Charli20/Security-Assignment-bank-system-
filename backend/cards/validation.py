from fastapi import HTTPException
import re
from datetime import datetime



# ==========================================
# Card Number Validation
# ==========================================

def validate_card_number(card_number:str):


    if not re.match(
        "^[0-9]{16}$",
        card_number
    ):

        raise HTTPException(

            status_code=400,

            detail="Invalid card number"

        )


    return True




# ==========================================
# PIN Validation
# ==========================================

def validate_pin(pin:str):


    if not re.match(
        "^[0-9]{4}$",
        pin
    ):

        raise HTTPException(

            status_code=400,

            detail="PIN must be 4 digits"

        )


    return True




# ==========================================
# Expiry Validation
# ==========================================

def validate_expiry(expiry:str):


    try:

        expiry_date = datetime.strptime(
            expiry,
            "%m/%y"
        )


        if expiry_date < datetime.now():

            raise HTTPException(

                status_code=400,

                detail="Card expired"

            )


    except ValueError:


        raise HTTPException(

            status_code=400,

            detail="Invalid expiry format"

        )


    return True