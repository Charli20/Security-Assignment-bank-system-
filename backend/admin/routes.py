from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from backend.database.connection import SessionLocal

from backend.authentication.rbac import admin_required

from backend.admin.service import AdminService



router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)



def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()



# ==========================================================
# USERS
# ==========================================================


@router.get("/users")
def users(
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.get_users()



@router.post("/users")
def create_user(
    data: dict,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.create_user(data)



@router.put("/users/{user_id}")
def update_user(
    user_id: int,
    data: dict,
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.update_user(
        user_id,
        data
    )



@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.delete_user(
        user_id
    )



# ==========================================================
# ACCOUNTS
# ==========================================================


@router.get("/accounts")
def accounts(
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.get_accounts()



@router.put("/accounts/block/{account_number}")
def block_account(
    account_number: str,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.block_account(
        account_number
    )



@router.put("/accounts/activate/{account_number}")
def activate_account(
    account_number: str,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.activate_account(
        account_number
    )





# ==========================================================
# TRANSACTIONS
# ==========================================================


@router.get("/transactions")
def transactions(
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.get_transactions()



@router.post("/transactions")
def create_transaction(
    data: dict,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.create_transaction(data)



@router.put("/transactions/{transaction_id}")
def update_transaction(
    transaction_id: int,
    data: dict,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.update_transaction(
        transaction_id,
        data
    )



@router.delete("/transactions/{transaction_id}")
def delete_transaction(
    transaction_id: int,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.delete_transaction(
        transaction_id
    )





# ==========================================================
# FRAUD ALERTS
# ==========================================================


@router.get("/fraud-alerts")
def fraud_alerts(
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.get_fraud_alerts()



@router.post("/fraud-alerts")
def create_fraud_alert(
    data: dict,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.create_fraud_alert(
        data
    )



@router.put("/fraud-alerts/{alert_id}")
def update_fraud_alert(
    alert_id: int,
    data: dict,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.update_fraud_alert(
        alert_id,
        data
    )



@router.delete("/fraud-alerts/{alert_id}")
def delete_fraud_alert(
    alert_id: int,
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.delete_fraud_alert(
        alert_id
    )





# ==========================================================
# LOGIN HISTORY
# ==========================================================


@router.get("/login-history")
def login_history(
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.get_login_history()





# ==========================================================
# AUDIT LOGS
# ==========================================================


@router.get("/audit-logs")
def audit_logs(
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.get_audit_logs()





# ==========================================================
# SECURITY LOGS
# ==========================================================


@router.get("/security-logs")
def security_logs(
    user=Depends(admin_required()),
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.get_security_logs()


@router.get("/dashboard")
def dashboard_stats(
    db: Session = Depends(get_db)
):

    service = AdminService(db)

    return service.get_dashboard_stats()


# from fastapi import (
# APIRouter,
# Depends
# )

# from sqlalchemy.orm import Session


# from backend.database.connection import SessionLocal


# from backend.authentication.rbac import admin_required


# from backend.admin.service import AdminService



# router = APIRouter(

#     prefix="/admin",

#     tags=["Admin"]

# )



# def get_db():

#     db = SessionLocal()

#     try:

#         yield db

#     finally:

#         db.close()




# # ======================================
# # USERS
# # ======================================


# @router.get("/users")
# def users(

#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.get_users()




# # ======================================
# # ACCOUNTS
# # ======================================


# @router.get("/accounts")
# def accounts(

#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.get_accounts()




# # ======================================
# # TRANSACTIONS
# # ======================================


# @router.get("/transactions")
# def transactions(

#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.get_transactions()




# # ======================================
# # FRAUD ALERTS
# # ======================================


# @router.get("/fraud-alerts")
# def fraud_alerts(

#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.get_fraud_alerts()




# # ======================================
# # BLOCK ACCOUNT
# # ======================================


# @router.put("/accounts/block/{account_number}")
# def block_account(

#     account_number:str,


#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.block_account(

#         account_number

#     )




# # ======================================
# # ACTIVATE ACCOUNT
# # ======================================


# @router.put("/accounts/activate/{account_number}")
# def activate_account(

#     account_number:str,


#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.activate_account(

#         account_number

#     )




# # ======================================
# # LOGIN HISTORY
# # ======================================


# @router.get("/login-history")
# def login_history(

#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.get_login_history()




# # ======================================
# # AUDIT LOGS
# # ======================================


# @router.get("/audit-logs")
# def audit_logs(

#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.get_audit_logs()




# # ======================================
# # WAF / SECURITY FILE LOGS
# # ======================================


# @router.get("/security-logs")
# def security_logs(

#     user=Depends(admin_required()),

#     db:Session=Depends(get_db)

# ):


#     service = AdminService(db)


#     return service.get_security_logs()