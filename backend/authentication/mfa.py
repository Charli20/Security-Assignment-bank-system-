import secrets
from datetime import datetime, timedelta

OTP_EXPIRY_MINUTES = 5

otp_storage = {}
pending_login = {}
pending_registration = {}


def generate_otp(email):
    otp = str(secrets.randbelow(900000) + 100000)
    otp_storage[email] = {
        "otp": otp,
        "expires": datetime.utcnow() + timedelta(minutes=OTP_EXPIRY_MINUTES),
    }
    return otp


def _otp_valid(email, otp):
    entry = otp_storage.get(email)
    if not entry:
        return False
    if datetime.utcnow() > entry["expires"]:
        del otp_storage[email]
        return False
    return entry["otp"] == otp


def verify_otp(email, otp):
    if _otp_valid(email, otp):
        del otp_storage[email]
        return True
    return False


def send_otp_notification(email, otp, purpose):
    banner = "=" * 60
    print(f"\n{banner}")
    print(f"  OTP DELIVERY (prototype — email simulated)")
    print(f"  Purpose : {purpose}")
    print(f"  To      : {email}")
    print(f"  OTP     : {otp}")
    print(f"  Expires : {OTP_EXPIRY_MINUTES} minutes")
    print(f"{banner}\n")


def store_pending_login(email, username, ip_address):
    pending_login[email] = {
        "username": username,
        "ip_address": ip_address,
        "expires": datetime.utcnow() + timedelta(minutes=OTP_EXPIRY_MINUTES),
    }


def pop_pending_login(email):
    entry = pending_login.pop(email, None)
    if not entry:
        return None
    if datetime.utcnow() > entry["expires"]:
        return None
    return entry


def store_pending_registration(email, username, password_hash, phone):
    pending_registration[email] = {
        "username": username,
        "password_hash": password_hash,
        "phone": phone,
        "expires": datetime.utcnow() + timedelta(minutes=OTP_EXPIRY_MINUTES),
    }


def pop_pending_registration(email):
    entry = pending_registration.pop(email, None)
    if not entry:
        return None
    if datetime.utcnow() > entry["expires"]:
        return None
    return entry
