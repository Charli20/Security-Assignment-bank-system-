from fastapi import (
APIRouter,
Depends
)


from backend.authentication.auth_service import verify_token

from backend.accounts.service import (

create_account,

get_account,

get_balance,

close_account

)



router = APIRouter(

prefix="/accounts",

tags=["Accounts"]

)





# ==========================================
# Create Account
# ==========================================


@router.post("/create")
def create(

    account_type:str,

    balance:float,

    user=Depends(verify_token)

):


    return create_account(

        user["customer_id"],

        account_type,

        balance

    )





# ==========================================
# Account Details
# ==========================================


@router.get("/{account_id}")
def details(

    account_id:int,

    user=Depends(verify_token)

):


    account = get_account(

        account_id,

        user["customer_id"]

    )


    return {


        "account_number":
        account.account_number,


        "type":
        account.account_type,


        "balance":
        float(account.balance),


        "status":
        account.status


    }





# ==========================================
# Balance
# ==========================================


@router.get("/{account_id}/balance")
def balance(

    account_id:int,

    user=Depends(verify_token)

):


    return get_balance(

        account_id,

        user["customer_id"]

    )





# ==========================================
# Close Account
# ==========================================


@router.put("/{account_id}/close")
def close(

    account_id:int,

    user=Depends(verify_token)

):


    return close_account(

        account_id,

        user["customer_id"]

    )