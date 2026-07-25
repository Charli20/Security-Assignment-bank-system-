from fastapi import HTTPException

from backend.database.connection import SessionLocal
from backend.database.models import Customer

from backend.authentication.password_hash import hash_password, verify_password
from backend.authentication.jwt import create_access_token
from backend.authentication.mfa import (
    generate_otp,
    verify_otp,
    send_otp_notification,
    store_pending_login,
    pop_pending_login,
    store_pending_registration,
    pop_pending_registration,
)
from backend.authentication.validation import (
    validate_username,
    validate_email,
    validate_password,
)
from backend.authentication.audit_helper import write_audit_log, write_login_history


def initiate_registration(username: str, email: str, password: str, phone: str = None):
    validate_username(username)
    validate_email(email)
    validate_password(password)

    db = SessionLocal()
    try:
        if db.query(Customer).filter(Customer.username == username).first():
            raise HTTPException(status_code=400, detail="Username already exists")
        if db.query(Customer).filter(Customer.email == email).first():
            raise HTTPException(status_code=400, detail="Email already exists")

        hashed_password = hash_password(password)
        store_pending_registration(email, username, hashed_password, phone)

        otp = generate_otp(email)
        send_otp_notification(email, otp, "Account Registration")

        write_audit_log(db, "OTP_SENT_REGISTER", username)

        return {
            "message": "OTP sent to your email. Check the backend terminal for the code (prototype).",
            "email": email,
            "requires_otp": True,
        }
    finally:
        db.close()


def complete_registration(email: str, otp: str):
    pending = pop_pending_registration(email)
    if not pending:
        raise HTTPException(status_code=400, detail="Registration session expired. Please register again.")

    if not verify_otp(email, otp):
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")

    db = SessionLocal()
    try:
        if db.query(Customer).filter(Customer.username == pending["username"]).first():
            raise HTTPException(status_code=400, detail="Username already exists")
        if db.query(Customer).filter(Customer.email == email).first():
            raise HTTPException(status_code=400, detail="Email already exists")

        customer = Customer(
            username=pending["username"],
            email=email,
            password_hash=pending["password_hash"],
            phone=pending["phone"],
            role="customer",
        )
        db.add(customer)
        db.commit()
        db.refresh(customer)

        write_audit_log(db, "CUSTOMER_REGISTER", customer.username)

        return {
            "message": "Customer registered successfully",
            "customer_id": customer.id,
        }
    finally:
        db.close()


def register_customer(username: str, email: str, password: str, phone: str = None):
    return initiate_registration(username, email, password, phone)


def authenticate_user(username: str, password: str, ip_address: str):
    db = SessionLocal()
    try:
        customer = db.query(Customer).filter(Customer.username == username).first()

        if not customer:
            write_login_history(db, None, ip_address, "FAILED")
            write_audit_log(db, "LOGIN_FAILED", username)
            raise HTTPException(status_code=401, detail="Invalid username or password")

        password_valid = verify_password(password, customer.password_hash)
        if not password_valid:
            write_login_history(db, customer.id, ip_address, "FAILED")
            write_audit_log(db, "LOGIN_FAILED", customer.username)
            raise HTTPException(status_code=401, detail="Invalid username or password")

        store_pending_login(customer.email, customer.username, ip_address)
        otp = generate_otp(customer.email)
        send_otp_notification(customer.email, otp, "Login Verification")

        write_audit_log(db, "OTP_SENT_LOGIN", customer.username)

        return {
            "message": "OTP sent to your email. Check the backend terminal for the code (prototype).",
            "email": customer.email,
            "requires_otp": True,
        }
    finally:
        db.close()


def verify_login_otp(email: str, otp: str):
    pending = pop_pending_login(email)
    if not pending:
        raise HTTPException(status_code=400, detail="Login session expired. Please log in again.")

    if not verify_otp(email, otp):
        db = SessionLocal()
        try:
            customer = db.query(Customer).filter(Customer.email == email).first()
            if customer:
                write_login_history(db, customer.id, pending["ip_address"], "OTP_FAILED")
                write_audit_log(db, "OTP_FAILED", customer.username)
        finally:
            db.close()
        raise HTTPException(status_code=401, detail="Invalid or expired OTP")

    db = SessionLocal()
    try:
        customer = db.query(Customer).filter(Customer.email == email).first()
        if not customer:
            raise HTTPException(status_code=404, detail="User not found")

        token = create_access_token(
            {
                "sub": customer.username,
                "role": customer.role,
                "customer_id": customer.id,
            }
        )

        write_login_history(db, customer.id, pending["ip_address"], "SUCCESS")
        write_audit_log(db, "LOGIN_SUCCESS", customer.username)

        return {
            "message": "Login successful",
            "access_token": token,
            "token_type": "bearer",
            "role": customer.role,
            "customer_id": customer.id,
        }
    finally:
        db.close()


def create_login_history(db, customer_id, ip_address, status):
    return write_login_history(db, customer_id, ip_address, status)


def logout_user(username):
    db = SessionLocal()
    try:
        write_audit_log(db, "LOGOUT", username)
        return {"message": "Logout successful"}
    finally:
        db.close()


def create_mfa(email):
    otp = generate_otp(email)
    send_otp_notification(email, otp, "MFA Demo")
    return {"message": "OTP generated (see backend terminal)", "email": email}


def verify_mfa_code(email, otp):
    if not verify_otp(email, otp):
        raise HTTPException(status_code=400, detail="Invalid OTP")
    return {"message": "MFA verification successful"}
