from fastapi import APIRouter, Depends


from backend.authentication.auth_service import verify_token


from backend.cards.service import (
    create_card,
    block_card,
    activate_card,
    get_customer_cards
)



router = APIRouter(

    prefix="/cards",

    tags=["Cards"]

)



# ==========================================
# Create Card
# ==========================================

@router.post("/create")
def create(

    account_id:int,

    pin:str,

    expiry:str,

    user=Depends(verify_token)

):


    return create_card(

        user["customer_id"],

        account_id,

        pin,

        expiry

    )





# ==========================================
# Get Customer Cards
# ==========================================

@router.get("/")
def cards(

    user=Depends(verify_token)

):


    return get_customer_cards(

        user["customer_id"]

    )





# ==========================================
# Block Card
# ==========================================

@router.put("/{card_id}/block")
def block(

    card_id:int,

    user=Depends(verify_token)

):


    return block_card(

        card_id,

        user["customer_id"]

    )





# ==========================================
# Activate Card
# ==========================================

@router.put("/{card_id}/activate")
def activate(

    card_id:int,

    user=Depends(verify_token)

):


    return activate_card(

        card_id,

        user["customer_id"]

    )