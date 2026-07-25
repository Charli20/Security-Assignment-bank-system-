from backend.security.firewall import firewall_filter
from fastapi import Request
import asyncio


print("==============================")
print("FIREWALL SECURITY TEST")
print("==============================")


# Fake Request Object

class FakeClient:

    def __init__(self, ip):
        self.host = ip



class FakeRequest:

    def __init__(self, ip):
        self.client = FakeClient(ip)



# ======================================
# TEST 1 : Blocked IP Test
# ======================================

print("\nTEST 1 : Blocked IP Test")


blocked_request = FakeRequest(
    "192.168.1.100"
)


response = asyncio.run(
    firewall_filter(blocked_request)
)


if response:

    print(
        "SUCCESS : Blocked IP rejected"
    )

else:

    print(
        "FAILED : Blocked IP allowed"
    )



# ======================================
# TEST 2 : Allowed IP Test
# ======================================

print("\nTEST 2 : Allowed IP Test")


allowed_request = FakeRequest(
    "192.168.1.20"
)


response = asyncio.run(
    firewall_filter(allowed_request)
)


if response is None:

    print(
        "SUCCESS : Allowed IP accepted"
    )

else:

    print(
        "FAILED : Allowed IP blocked"
    )



# ======================================
# TEST 3 : Second Block Rule
# ======================================

print("\nTEST 3 : Multiple Block Rules")


blocked_request2 = FakeRequest(
    "10.0.0.50"
)


response = asyncio.run(
    firewall_filter(blocked_request2)
)


if response:

    print(
        "SUCCESS : Second blocked IP rejected"
    )

else:

    print(
        "FAILED : Second blocked IP accepted"
    )



# ======================================
# TEST 4 : Unknown IP
# ======================================

print("\nTEST 4 : Unknown IP Test")


unknown_request = FakeRequest(
    "8.8.8.8"
)


response = asyncio.run(
    firewall_filter(unknown_request)
)


if response is None:

    print(
        "SUCCESS : Unknown IP allowed"
    )

else:

    print(
        "FAILED : Unknown IP blocked"
    )


print(
    "\n=============================="
)

print(
    "Firewall Security Test Completed"
)

print(
    "=============================="
)