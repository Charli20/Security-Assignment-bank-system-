from backend.authentication.mfa import (
    generate_otp,
    verify_otp
)


print("==============================")
print("MFA OTP SECURITY TEST")
print("==============================")


# ==========================================
# TEST 1
# Generate OTP
# ==========================================

email = "manjitha@test.com"


print("\nTEST 1: OTP Generation")


otp = generate_otp(email)


print("Generated OTP:")
print(otp)



# ==========================================
# TEST 2
# Correct OTP verification
# ==========================================


print("\nTEST 2: Correct OTP Verification")


result = verify_otp(
    email,
    otp
)


if result:

    print("SUCCESS : Correct OTP accepted")

else:

    print("FAILED : Correct OTP rejected")




# ==========================================
# TEST 3
# Wrong OTP verification
# ==========================================


print("\nTEST 3: Wrong OTP Verification")


# Generate new OTP first

otp2 = generate_otp(email)



wrong_otp = "123456"



result = verify_otp(
    email,
    wrong_otp
)


if result:

    print("FAILED : Wrong OTP accepted")

else:

    print("SUCCESS : Wrong OTP rejected")





# ==========================================
# TEST 4
# OTP Cannot be reused
# ==========================================


print("\nTEST 4: OTP Reuse Protection")



otp3 = generate_otp(email)


first_attempt = verify_otp(
    email,
    otp3
)


second_attempt = verify_otp(
    email,
    otp3
)



print(
    "First Attempt:",
    first_attempt
)


print(
    "Second Attempt:",
    second_attempt
)



if first_attempt and not second_attempt:

    print(
        "SUCCESS : OTP removed after usage"
    )

else:

    print(
        "FAILED : OTP reuse possible"
    )



print("\n==============================")
print("MFA TEST COMPLETE")
print("==============================")