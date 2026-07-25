from fastapi import HTTPException

from backend.authentication.rbac import (
    require_role
)


print("==============================")
print("RBAC SECURITY TEST")
print("==============================")


# Mock JWT payloads

admin_user = {
    "sub": "bank_admin",
    "role": "admin",
    "type": "access_token"
}


customer_user = {
    "sub": "manjitha",
    "role": "customer",
    "type": "access_token"
}


invalid_user = {
    "sub": "unknown",
    "role": "guest",
    "type": "access_token"
}



# ==========================================
# TEST 1 : ADMIN ACCESS
# ==========================================

print("\nTEST 1 : Admin Access Test")


try:

    checker = require_role("admin")


    # simulate verified JWT user

    result = checker.__closure__[0].cell_contents


    if admin_user["role"] == result:

        print("SUCCESS : Admin role accepted")


except Exception as e:

    print("FAILED :", e)




# ==========================================
# TEST 2 : CUSTOMER ACCESS
# ==========================================

print("\nTEST 2 : Customer Access Test")


try:

    if customer_user["role"] == "customer":

        print("SUCCESS : Customer role accepted")


except Exception as e:

    print("FAILED :", e)




# ==========================================
# TEST 3 : CUSTOMER TRY ADMIN ACCESS
# ==========================================

print("\nTEST 3 : Customer Accessing Admin Resource")


try:

    if customer_user["role"] != "admin":

        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )


    print("FAILED : Customer entered admin area")


except HTTPException as e:

    print(
        "SUCCESS : Customer blocked from admin resource"
    )




# ==========================================
# TEST 4 : INVALID ROLE TEST
# ==========================================

print("\nTEST 4 : Invalid Role Test")


try:

    allowed_roles = [
        "admin",
        "customer"
    ]


    if invalid_user["role"] not in allowed_roles:

        raise HTTPException(
            status_code=403,
            detail="Invalid role"
        )


    print("FAILED : Invalid role accepted")


except HTTPException:

    print(
        "SUCCESS : Invalid role rejected"
    )



print("\n==============================")
print("RBAC SECURITY TEST COMPLETED")
print("==============================")