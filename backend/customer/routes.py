from fastapi import (
APIRouter,
Depends
)

from sqlalchemy.orm import Session

from backend.database.connection import SessionLocal

from backend.authentication.auth_service import verify_token

from backend.customer.service import CustomerService



router = APIRouter(

    prefix="/customer",

    tags=["Customer"]

)



# ==========================================
# DATABASE DEPENDENCY
# ==========================================

def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()



# ==========================================
# PROFILE
# ==========================================

@router.get("/profile")
def profile(

    user=Depends(verify_token),

    db:Session=Depends(get_db)

):


    service = CustomerService(db)



    return service.get_profile(

        user["customer_id"]

    )





# ==========================================
# UPDATE PROFILE
# ==========================================


@router.put("/profile")
def update_profile(

    phone:str,

    user=Depends(verify_token),

    db:Session=Depends(get_db)

):


    service = CustomerService(db)



    return service.update_profile(

        user["customer_id"],

        phone

    )





# ==========================================
# ACCOUNTS
# ==========================================


@router.get("/accounts")
def accounts(

    user=Depends(verify_token),

    db:Session=Depends(get_db)

):


    service = CustomerService(db)



    return service.get_accounts(

        user["customer_id"]

    )





# ==========================================
# TRANSACTIONS
# ==========================================


@router.get("/transactions")
def transactions(

    user=Depends(verify_token),

    db:Session=Depends(get_db)

):


    service = CustomerService(db)



    return service.get_transactions(

        user["customer_id"]

    )