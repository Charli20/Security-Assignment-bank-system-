from backend.security.waf import waf_filter
import asyncio


print("==============================")
print("WAF SECURITY TEST")
print("==============================")


# Fake request objects

class FakeURL:

    def __init__(self, url):
        self.url = url


class FakeRequest:

    def __init__(self, url):
        self.url = url



# ======================================
# TEST 1 : SQL Injection
# ======================================

print("\nTEST 1 : SQL Injection Attack")


request = FakeRequest(
    "http://bank.com/login?username=' OR 1=1 --"
)


response = asyncio.run(
    waf_filter(request)
)


if response:

    print(
        "SUCCESS : SQL Injection blocked"
    )

else:

    print(
        "FAILED : SQL Injection allowed"
    )



# ======================================
# TEST 2 : SQL DROP Command
# ======================================

print("\nTEST 2 : Database Attack")


request = FakeRequest(
    "http://bank.com/user?id=DROP TABLE customers"
)


response = asyncio.run(
    waf_filter(request)
)


if response:

    print(
        "SUCCESS : Dangerous SQL command blocked"
    )

else:

    print(
        "FAILED : SQL command allowed"
    )



# ======================================
# TEST 3 : XSS Attack
# ======================================

print("\nTEST 3 : XSS Attack")


request = FakeRequest(
    "http://bank.com/search?q=javascript:alert(1)"
)


response = asyncio.run(
    waf_filter(request)
)


if response:

    print(
        "SUCCESS : XSS payload blocked"
    )

else:

    print(
        "FAILED : XSS payload allowed"
    )



# ======================================
# TEST 4 : Normal Request
# ======================================

print("\nTEST 4 : Normal User Request")


request = FakeRequest(
    "http://bank.com/account/profile"
)


response = asyncio.run(
    waf_filter(request)
)


if response is None:

    print(
        "SUCCESS : Normal request allowed"
    )

else:

    print(
        "FAILED : Normal request blocked"
    )


print("\n==============================")
print("WAF SECURITY TEST COMPLETED")
print("==============================")