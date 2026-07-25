from backend.database.backup import create_backup
import os


print("==============================")
print("BACKUP SECURITY TEST")
print("==============================")


print("\nTEST 1 : Create PostgreSQL Backup")


backup = create_backup()


if os.path.exists(backup):

    print(
        "SUCCESS : Database backup created"
    )

else:

    print(
        "FAILED : Backup not created"
    )



print("\nTEST 2 : Backup File Size Check")


size = os.path.getsize(
    backup
)


if size > 0:

    print(
        "SUCCESS : Backup contains data"
    )

else:

    print(
        "FAILED : Empty backup"
    )



print("\nBackup Location:")

print(
    backup
)