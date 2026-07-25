from backend.database.connection import SessionLocal
from backend.database.models import AuditLog


db = SessionLocal()


print("==============================")
print("AUDIT LOG TEST")
print("==============================")


# simulate system action


audit = AuditLog(

    action="Large transaction blocked by fraud detection",

    username="manjitha_test"

)


db.add(audit)

db.commit()

db.refresh(audit)



print("\nAudit Log Created")


print(
audit.action
)


print(
audit.username
)



# Check database


logs = db.query(AuditLog).all()


print("\nAudit Database Records")


for log in logs:

    print("----------------")

    print(
    "Action:",
    log.action
    )

    print(
    "User:",
    log.username
    )


db.close()


print("\nAUDIT TEST COMPLETE")