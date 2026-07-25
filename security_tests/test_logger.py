import os

from backend.security.logger import (
    log_request,
    log_security
)


print("==============================")
print("LOGGER SECURITY TEST")
print("==============================")


# Log directory location

BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)

LOG_DIR = os.path.join(
    BASE_DIR,
    "backend",
    "logs"
)


ACCESS_LOG = os.path.join(
    LOG_DIR,
    "access.log"
)

SECURITY_LOG = os.path.join(
    LOG_DIR,
    "security.log"
)



# ======================================
# TEST 1 : Access Log Creation
# ======================================

print("\nTEST 1 : Access Logging")


log_request(
    "GET",
    "/customer/profile",
    "192.168.1.20",
    200
)


if os.path.exists(ACCESS_LOG):

    print(
        "SUCCESS : Access log created"
    )

else:

    print(
        "FAILED : Access log missing"
    )



# ======================================
# TEST 2 : Security Log Creation
# ======================================

print("\nTEST 2 : Security Event Logging")


log_security(
    "Suspicious login attempt detected"
)


if os.path.exists(SECURITY_LOG):

    print(
        "SUCCESS : Security log created"
    )

else:

    print(
        "FAILED : Security log missing"
    )



# ======================================
# TEST 3 : Verify Access Log Content
# ======================================

print("\nTEST 3 : Access Log Content")


with open(
    ACCESS_LOG,
    "r"
) as file:

    content = file.read()



if "GET" in content and "192.168.1.20" in content:

    print(
        "SUCCESS : Access event recorded"
    )

else:

    print(
        "FAILED : Access event missing"
    )



# ======================================
# TEST 4 : Verify Security Log Content
# ======================================

print("\nTEST 4 : Security Log Content")


with open(
    SECURITY_LOG,
    "r"
) as file:

    content = file.read()



if "Suspicious login attempt detected" in content:

    print(
        "SUCCESS : Security event recorded"
    )

else:

    print(
        "FAILED : Security event missing"
    )



print("\n==============================")
print("LOGGER SECURITY TEST COMPLETED")
print("==============================")