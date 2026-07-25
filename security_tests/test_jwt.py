from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from backend.authentication.jwt import create_access_token
from backend.authentication.auth_service import verify_token
from backend.config import (SECRET_KEY, ALGORITHM)

print("--------------------JWT Security Test---------------------")

# TEST 1: Create a JWT token
user_data = {"sub": "manjitha_test", "role": "customer","customer_id": 12}
token = create_access_token(data=user_data)
print("Generated JWT Token:", token)

#TEST 2: Verify the JWT token
try:
    payload = jwt.decode(token,SECRET_KEY, algorithms=[ALGORITHM])
    print("Token Valid")
    print("username:", payload["sub"])
    print("role:", payload["role"])
    print("customer_id:", payload["customer_id"])

except JWTError:
    print("Token Invalid")

#TEST 3: INVALID TOKEN TEST
print("\n--------------------INVALID TOKEN TEST---------------------")
fake_token = token + "123"
try:
    jwt.decode(fake_token, SECRET_KEY, algorithms=[ALGORITHM])
    print("FAILED : Invalid token was accepted")

except JWTError:
    print("SUCCESS : Invalid token was rejected")

#TEST 4: EXPIRED TOKEN TEST
print("\n--------------------EXPIRED TOKEN TEST---------------------")
expired_payload = {"sub": "expired_user","role":"customer","exp": datetime.now(timezone.utc) - timedelta(minutes=1)}

expired_token = jwt.encode(expired_payload, SECRET_KEY, algorithm=ALGORITHM)

try:
    jwt.decode(expired_token, SECRET_KEY, algorithms=[ALGORITHM])
    print("FAILED : Expired token was accepted")
except JWTError:
    print("SUCCESS : Expired token was rejected")

print("\n--------------------JWT Security Test Completed---------------------") 
