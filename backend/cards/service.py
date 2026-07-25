from fastapi import HTTPException

from backend.database.connection import SessionLocal

from backend.database.models import Card, Account

from backend.encryption.card_encryption import (
    encrypt_card_number,
    decrypt_card_number,
    encrypt_expiry,
    decrypt_expiry
)

from backend.cards.validation import (
    validate_pin,
    validate_expiry
)

from datetime import datetime

import random

import hashlib


# ==========================================
# Generate Card Number
# ==========================================

def generate_card_number():

    return str(

        random.randint(
            1000000000000000,
            9999999999999999
        )

    )


# ==========================================
# Hash PIN
# ==========================================

def hash_pin(pin):

    return hashlib.sha256(

        pin.encode()

    ).hexdigest()



# ==========================================
# Create Card
# ==========================================

def create_card(

    customer_id:int,

    account_id:int,

    pin:str,

    expiry:str

):

    validate_pin(pin)

    validate_expiry(expiry)



    db = SessionLocal()


    try:


        account = db.query(Account).filter(

            Account.id == account_id,

            Account.customer_id == customer_id

        ).first()



        if not account:


            raise HTTPException(

                status_code=404,

                detail="Account not found"

            )



        # Generate plain card number temporarily

        card_number = generate_card_number()



        # Encrypt sensitive data before saving

        encrypted_card_number = encrypt_card_number(
            card_number
        )


        encrypted_expiry = encrypt_expiry(
            expiry
        )



        card = Card(

            customer_id=customer_id,

            account_id=account_id,

            card_number=encrypted_card_number,

            expiry_date=encrypted_expiry,

            pin_hash=hash_pin(pin),

            card_type="DEBIT",

            status="ACTIVE",

            created_at=datetime.now()

        )



        db.add(card)


        db.commit()


        db.refresh(card)



        return {


            "status":"SUCCESS",


            "message":
            "Card created successfully",


            "card":{


                "id":
                card.id,


                # Decrypt only for response

                "card_number":
                decrypt_card_number(
                    card.card_number
                ),


                "expiry":
                decrypt_expiry(
                    card.expiry_date
                ),


                "type":
                card.card_type,


                "status":
                card.status


            }


        }



    finally:


        db.close()





# ==========================================
# Get Customer Cards
# ==========================================

def get_customer_cards(customer_id:int):

    db = SessionLocal()



    try:



        cards = db.query(Card).filter(

            Card.customer_id == customer_id

        ).all()



        result=[]



        for card in cards:



            result.append({


                "id":
                card.id,


                # Decrypt before displaying

                "card_number":
                decrypt_card_number(
                    card.card_number
                ),


                "expiry":
                decrypt_expiry(
                    card.expiry_date
                ),


                "card_type":
                card.card_type,


                "status":
                card.status,


                "created_at":
                card.created_at


            })




        return {


            "status":"SUCCESS",


            "cards":result


        }




    finally:


        db.close()





# ==========================================
# Block Card
# ==========================================

def block_card(

    card_id:int,

    customer_id:int

):

    db = SessionLocal()



    try:



        card = db.query(Card).filter(

            Card.id == card_id,

            Card.customer_id == customer_id

        ).first()



        if not card:


            raise HTTPException(

                status_code=404,

                detail="Card not found"

            )



        card.status="BLOCKED"



        db.commit()



        return {


            "status":"SUCCESS",


            "message":
            "Card blocked successfully"


        }



    finally:


        db.close()





# ==========================================
# Activate Card
# ==========================================

def activate_card(

    card_id:int,

    customer_id:int

):

    db = SessionLocal()



    try:



        card = db.query(Card).filter(

            Card.id == card_id,

            Card.customer_id == customer_id

        ).first()



        if not card:


            raise HTTPException(

                status_code=404,

                detail="Card not found"

            )



        card.status="ACTIVE"



        db.commit()



        return {


            "status":"SUCCESS",


            "message":
            "Card activated successfully"


        }



    finally:


        db.close()

# from fastapi import HTTPException

# from backend.database.connection import SessionLocal

# from backend.database.models import Card, Account
# from backend.encryption.card_encryption import (
#     encrypt_card_number,
#     decrypt_card_number,
#     encrypt_expiry
# )

# from backend.cards.validation import (
#     validate_pin,
#     validate_expiry
# )


# from datetime import datetime

# import random

# import hashlib




# # ==========================================
# # Generate Card Number
# # ==========================================

# def generate_card_number():

#     return str(

#         random.randint(
#             1000000000000000,
#             9999999999999999
#         )

#     )





# # ==========================================
# # Hash PIN
# # ==========================================

# def hash_pin(pin):

#     return hashlib.sha256(

#         pin.encode()

#     ).hexdigest()





# # ==========================================
# # Create Card
# # ==========================================

# def create_card(

#     customer_id:int,

#     account_id:int,

#     pin:str,

#     expiry:str

# ):


#     validate_pin(pin)

#     validate_expiry(expiry)



#     db = SessionLocal()


#     try:



#         account = db.query(Account).filter(

#             Account.id == account_id,

#             Account.customer_id == customer_id

#         ).first()



#         if not account:


#             raise HTTPException(

#                 status_code=404,

#                 detail="Account not found"

#             )




#         card_number = generate_card_number()


#         encrypted_card_number = encrypt_card_number(card_number)
#         encrypted_expiry = encrypt_expiry(expiry)
#         card = Card(customer_id=customer_id,account_id=account_id,card_number=encrypted_card_number,expiry_date=encrypted_expiry,pin_hash=hash_pin(pin),
#                     card_type="DEBIT",status="ACTIVE",created_at=datetime.now())

#         db.add(card)

#         db.commit()


#         db.refresh(card)



#         return {


#             "status":"SUCCESS",


#             "message":
#             "Card created successfully",


#             "card":{


#                 "id":card.id,


#                 "card_number":
#                 decrypt_card_number(card.card_number),


#                 "expiry":
#                 card.expiry_date,


#                 "type":
#                 card.card_type,


#                 "status":
#                 card.status


#             }


#         }



#     finally:


#         db.close()







# # ==========================================
# # Get Customer Cards
# # ==========================================

# def get_customer_cards(customer_id:int):


#     db = SessionLocal()



#     try:



#         cards = db.query(Card).filter(

#             Card.customer_id == customer_id

#         ).all()



#         result=[]



#         for card in cards:



#             result.append({


#                 "id":
#                 card.id,


#                 "card_number":
#                 card.card_number,


#                 "expiry":
#                 card.expiry_date,


#                 "card_type":
#                 card.card_type,


#                 "status":
#                 card.status,


#                 "created_at":
#                 card.created_at


#             })




#         return {


#             "status":"SUCCESS",


#             "cards":result


#         }




#     finally:


#         db.close()







# # ==========================================
# # Block Card
# # ==========================================

# def block_card(

#     card_id:int,

#     customer_id:int

# ):


#     db = SessionLocal()



#     try:



#         card = db.query(Card).filter(

#             Card.id == card_id,

#             Card.customer_id == customer_id

#         ).first()



#         if not card:


#             raise HTTPException(

#                 status_code=404,

#                 detail="Card not found"

#             )



#         card.status="BLOCKED"



#         db.commit()



#         return {


#             "status":"SUCCESS",


#             "message":
#             "Card blocked successfully"


#         }



#     finally:


#         db.close()







# # ==========================================
# # Activate Card
# # ==========================================

# def activate_card(

#     card_id:int,

#     customer_id:int

# ):


#     db = SessionLocal()



#     try:



#         card = db.query(Card).filter(

#             Card.id == card_id,

#             Card.customer_id == customer_id

#         ).first()



#         if not card:


#             raise HTTPException(

#                 status_code=404,

#                 detail="Card not found"

#             )




#         card.status="ACTIVE"



#         db.commit()



#         return {


#             "status":"SUCCESS",


#             "message":
#             "Card activated successfully"


#         }



#     finally:


#         db.close()