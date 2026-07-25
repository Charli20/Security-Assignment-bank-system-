from backend.authentication.password_hash import (
    hash_password,
    verify_password
)


password = "MySecret123"


# Create hash

hashed_password = hash_password(password)


print("Original password:")
print(password)


print("\nGenerated Hash:")
print(hashed_password)


# Verify correct password

result = verify_password(
    password,
    hashed_password
)


print("\nCorrect password verification:")
print(result)



# Verify wrong password

wrong_result = verify_password(
    "WrongPassword",
    hashed_password
)


print("\nWrong password verification:")
print(wrong_result)