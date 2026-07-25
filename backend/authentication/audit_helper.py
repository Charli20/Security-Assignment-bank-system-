from backend.database.models import AuditLog, LoginHistory


def write_audit_log(db, action, username):
    audit = AuditLog(action=action, username=username)
    db.add(audit)
    db.commit()
    return audit


def write_login_history(db, customer_id, ip_address, status):
    record = LoginHistory(
        customer_id=customer_id,
        ip_address=ip_address,
        status=status,
    )
    db.add(record)
    db.commit()
    return record
