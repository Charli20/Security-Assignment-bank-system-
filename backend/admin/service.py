import os

from backend.database.database_service import DatabaseService


class AdminService:

    def __init__(self, db):
        self.database = DatabaseService(db)


    # ==========================================================
    # USERS
    # ==========================================================

    def get_users(self):

        users = self.database.get_all_customers()

        result = []

        for user in users:
            result.append({

                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
                "created_at": user.created_at

            })

        return {
            "status": "SUCCESS",
            "users": result
        }



    def create_user(self, data):

        user = self.database.create_customer(

            username=data["username"],
            email=data["email"],
            password_hash=data["password_hash"],
            phone=data.get("phone"),
            role=data.get("role", "customer")

        )

        return {

            "status": "SUCCESS",
            "message": "User created",
            "user_id": user.id

        }



    def update_user(self, user_id, data):

        user = self.database.update_customer(

            user_id,
            username=data.get("username"),
            email = data.get("email"),
            
            role=data.get("role")

        )

        if not user:

            return {

                "status": "FAILED",
                "message": "User not found"

            }


        return {

            "status": "SUCCESS",
            "message": "User updated",

            "user": {
                "id":user.id,
                "username":user.username,
                "email":user.email,
                "phone":user.phone,
                "role":user.role
                
            }

        }



    def delete_user(self, user_id):

        user = self.database.deactivate_customer(user_id)


        if not user:

            return {

                "status": "FAILED",
                "message": "User not found"

            }


        return {

            "status": "SUCCESS",
            "message": "User deactivated"

        }



    # ==========================================================
    # ACCOUNTS
    # ==========================================================


    def get_accounts(self):

        accounts = self.database.get_all_accounts()

        result = []


        for account in accounts:

            result.append({

                "id": account.id,
                "account_number": account.account_number,
                "customer_id": account.customer_id,
                "type": account.account_type,
                "balance": float(account.balance),
                "status": account.status

            })


        return {

            "status": "SUCCESS",
            "accounts": result

        }



    # ==========================================================
    # TRANSACTIONS
    # ==========================================================


    def get_transactions(self):

        transactions = self.database.get_all_transactions()

        result = []


        for transaction in transactions:

            result.append({

                "id": transaction.id,
                "transaction_id": transaction.transaction_id,
                "sender": transaction.sender_account,
                "receiver": transaction.receiver_account,
                "amount": float(transaction.amount),
                "type": transaction.transaction_type,
                "status": transaction.status,
                "time": transaction.transaction_time

            })


        return {

            "status": "SUCCESS",
            "transactions": result

        }



    def create_transaction(self, data):

        transaction = self.database.save_transaction(data)


        return {

            "status": "SUCCESS",
            "message": "Transaction created",
            "transaction_id": transaction.id

        }



    def update_transaction(self, transaction_id, data):

        transaction = self.database.update_transaction(
            transaction_id,
            data
        )


        if not transaction:

            return {

                "status": "FAILED",
                "message": "Transaction not found"

            }


        return {

            "status": "SUCCESS",
            "message": "Transaction updated"

        }



    def delete_transaction(self, transaction_id):

        transaction = self.database.delete_transaction(transaction_id)


        if not transaction:

            return {

                "status": "FAILED",
                "message": "Transaction not found"

            }


        return {

            "status": "SUCCESS",
            "message": "Transaction deleted"

        }




    # ==========================================================
    # FRAUD ALERTS
    # ==========================================================


    def get_fraud_alerts(self):

        alerts = self.database.get_fraud_alerts()

        result = []


        for alert in alerts:

            result.append({

                "id": alert.id,
                "transaction_id": alert.transaction_id,
                "risk_score": float(alert.risk_score),
                "risk_level": alert.risk_level,
                "reason": alert.reason,
                "action": alert.action_taken

            })


        return {

            "status": "SUCCESS",
            "fraud_alerts": result

        }




    def create_fraud_alert(self, data):

        alert = self.database.create_fraud_alert(data)


        return {

            "status": "SUCCESS",
            "message": "Fraud alert created",
            "alert_id": alert.id

        }



    def update_fraud_alert(self, alert_id, data):

        alert = self.database.update_fraud_alert(
            alert_id,
            data
        )


        if not alert:

            return {

                "status": "FAILED",
                "message": "Fraud alert not found"

            }


        return {

            "status": "SUCCESS",
            "message": "Fraud alert updated"

        }




    def delete_fraud_alert(self, alert_id):

        alert = self.database.delete_fraud_alert(alert_id)


        if not alert:

            return {

                "status": "FAILED",
                "message": "Fraud alert not found"

            }


        return {

            "status": "SUCCESS",
            "message": "Fraud alert deleted"

        }




    # ==========================================================
    # ACCOUNT BLOCK / ACTIVATE
    # ==========================================================


    def block_account(self, account_number):

        account = self.database.block_account(account_number)


        if not account:

            return {

                "status": "FAILED",
                "message": "Account not found"

            }


        self.database.create_audit_log(
            "ACCOUNT_BLOCKED",
            account_number
        )


        return {

            "status": "SUCCESS",
            "message": "Account blocked"

        }



    def activate_account(self, account_number):

        account = self.database.activate_account(account_number)


        if not account:

            return {

                "status": "FAILED",
                "message": "Account not found"

            }


        self.database.create_audit_log(
            "ACCOUNT_ACTIVATED",
            account_number
        )


        return {

            "status": "SUCCESS",
            "message": "Account activated"

        }



    # ==========================================================
    # LOGS
    # ==========================================================


    def get_login_history(self, limit=100):

        records = self.database.get_login_history(limit)

        result=[]


        for record in records:

            result.append({

                "id": record.id,
                "customer_id": record.customer_id,
                "ip_address": record.ip_address,
                "login_time": record.login_time.isoformat()
                if record.login_time else None,
                "status": record.status

            })


        return {

            "status":"SUCCESS",
            "login_history":result

        }



    def get_audit_logs(self, limit=100):

        logs = self.database.get_audit_logs(limit)

        result=[]


        for log in logs:

            result.append({

                "id":log.id,
                "action":log.action,
                "username":log.username,
                "log_time":log.log_time.isoformat()
                if log.log_time else None

            })


        return {

            "status":"SUCCESS",
            "audit_logs":result

        }




    def get_security_logs(self, lines=50):

        base_dir = os.path.dirname(os.path.dirname(__file__))
        log_dir = os.path.join(base_dir,"logs")


        def tail_file(filename):

            path=os.path.join(log_dir,filename)


            if not os.path.exists(path):

                return []


            with open(
                path,
                "r",
                encoding="utf-8",
                errors="replace"
            ) as handle:

                content=handle.readlines()


            return [
                line.rstrip("\n")
                for line in content[-lines:]
            ]



        return {

            "status":"SUCCESS",

            "security_log":
                tail_file("security.log"),

            "access_log":
                tail_file("access.log"),

            "waf_demo_urls":[

                "http://localhost:8000/health?user=' OR 1=1 --",

                "http://localhost:8000/health?q=javascript:alert(1)"

            ]

        }


    def get_dashboard_stats(self):
        return {
            "status": "SUCCESS",
            "stats": {
                "users": self.database.get_user_count(),    
                "accounts": self.database.get_account_count(),
                "transactions": self.database.get_transaction_count(),  
                "fraud_alerts": self.database.get_fraud_alert_count()
            }
        }


# import os

# from backend.database.database_service import DatabaseService



# class AdminService:



#     def __init__(self, db):

#         self.database = DatabaseService(db)



#     # ======================================
#     # GET ALL USERS
#     # ======================================

#     def get_users(self):


#         users = (
#             self.database
#             .get_all_customers()
#         )


#         result=[]


#         for user in users:


#             result.append({

#                 "id":
#                 user.id,


#                 "username":
#                 user.username,


#                 "email":
#                 user.email,


#                 "role":
#                 user.role,


#                 "created_at":
#                 user.created_at

#             })


#         return {


#             "status":
#             "SUCCESS",


#             "users":
#             result

#         }



#     # ======================================
#     # GET ACCOUNTS
#     # ======================================


#     def get_accounts(self):


#         accounts = (
#             self.database
#             .get_all_accounts()
#         )


#         result=[]


#         for account in accounts:


#             result.append({


#                 "id":
#                 account.id,


#                 "account_number":
#                 account.account_number,


#                 "customer_id":
#                 account.customer_id,


#                 "type":
#                 account.account_type,


#                 "balance":
#                 float(account.balance),


#                 "status":
#                 account.status


#             })


#         return {


#             "status":
#             "SUCCESS",


#             "accounts":
#             result

#         }



#     # ======================================
#     # TRANSACTIONS
#     # ======================================


#     def get_transactions(self):


#         transactions = (
#             self.database
#             .get_all_transactions()
#         )


#         result=[]


#         for transaction in transactions:


#             result.append({


#                 "transaction_id":
#                 transaction.transaction_id,


#                 "sender":
#                 transaction.sender_account,


#                 "receiver":
#                 transaction.receiver_account,


#                 "amount":
#                 float(transaction.amount),


#                 "type":
#                 transaction.transaction_type,


#                 "status":
#                 transaction.status,


#                 "time":
#                 transaction.transaction_time


#             })


#         return {


#             "status":
#             "SUCCESS",


#             "transactions":
#             result

#         }




#     # ======================================
#     # FRAUD ALERTS
#     # ======================================


#     def get_fraud_alerts(self):


#         alerts = (
#             self.database
#             .get_fraud_alerts()
#         )


#         result=[]


#         for alert in alerts:


#             result.append({


#                 "id":
#                 alert.id,


#                 "transaction_id":
#                 alert.transaction_id,


#                 "risk_score":
#                 float(alert.risk_score),


#                 "risk_level":
#                 alert.risk_level,


#                 "reason":
#                 alert.reason,


#                 "action":
#                 alert.action_taken

#             })


#         return {


#             "status":
#             "SUCCESS",


#             "fraud_alerts":
#             result

#         }



#     # ======================================
#     # BLOCK ACCOUNT
#     # ======================================


#     def block_account(
#         self,
#         account_number
#     ):


#         account = (
#             self.database
#             .block_account(
#                 account_number
#             )
#         )


#         if not account:


#             return {

#                 "status":
#                 "FAILED",

#                 "message":
#                 "Account not found"

#             }



#         self.database.create_audit_log("ACCOUNT_BLOCKED", account_number)

#         return {


#             "status":
#             "SUCCESS",

#             "message":
#             "Account blocked"

#         }




#     # ======================================
#     # ACTIVATE ACCOUNT
#     # ======================================


#     def activate_account(
#         self,
#         account_number
#     ):


#         account = (
#             self.database
#             .activate_account(
#                 account_number
#             )
#         )


#         if not account:


#             return {


#                 "status":
#                 "FAILED",

#                 "message":
#                 "Account not found"

#             }



#         self.database.create_audit_log("ACCOUNT_ACTIVATED", account_number)

#         return {


#             "status":
#             "SUCCESS",

#             "message":
#             "Account activated"

#         }


#     def get_login_history(self, limit=100):
#         records = self.database.get_login_history(limit)
#         result = []
#         for record in records:
#             result.append({
#                 "id": record.id,
#                 "customer_id": record.customer_id,
#                 "ip_address": record.ip_address,
#                 "login_time": record.login_time.isoformat() if record.login_time else None,
#                 "status": record.status,
#             })
#         return {"status": "SUCCESS", "login_history": result}


#     def get_audit_logs(self, limit=100):
#         logs = self.database.get_audit_logs(limit)
#         result = []
#         for log in logs:
#             result.append({
#                 "id": log.id,
#                 "action": log.action,
#                 "username": log.username,
#                 "log_time": log.log_time.isoformat() if log.log_time else None,
#             })
#         return {"status": "SUCCESS", "audit_logs": result}


#     def get_security_logs(self, lines=50):
#         base_dir = os.path.dirname(os.path.dirname(__file__))
#         log_dir = os.path.join(base_dir, "logs")

#         def tail_file(filename):
#             path = os.path.join(log_dir, filename)
#             if not os.path.exists(path):
#                 return []
#             with open(path, "r", encoding="utf-8", errors="replace") as handle:
#                 content = handle.readlines()
#             return [line.rstrip("\n") for line in content[-lines:]]

#         return {
#             "status": "SUCCESS",
#             "security_log": tail_file("security.log"),
#             "access_log": tail_file("access.log"),
#             "waf_demo_urls": [
#                 "http://localhost:8000/health?user=' OR 1=1 --",
#                 "http://localhost:8000/health?q=javascript:alert(1)",
#             ],
#         }