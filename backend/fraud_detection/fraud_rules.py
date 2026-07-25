# fraud_detection/fraud_rules.py



class FraudRules:



    MAX_AMOUNT = 500000


    MAX_TRANSACTION_COUNT = 5



    SUSPICIOUS_COUNTRIES = [

        "UNKNOWN",

        "HIGH_RISK"

    ]





    @staticmethod
    def check_amount(transaction):


        amount = transaction.get(
            "amount",
            0
        )


        if amount > FraudRules.MAX_AMOUNT:


            return {


                "fraud": True,


                "reason":
                "Large transaction amount detected"

            }



        return {


            "fraud": False

        }







    @staticmethod
    def check_frequency(transaction):


        count = transaction.get(

            "transaction_count",

            0

        )



        if count > FraudRules.MAX_TRANSACTION_COUNT:


            return {


                "fraud": True,


                "reason":
                "Too many transactions detected"

            }



        return {


            "fraud": False

        }








    @staticmethod
    def check_country(transaction):


        country = transaction.get(

            "country",

            ""

        )



        if country in FraudRules.SUSPICIOUS_COUNTRIES:


            return {


                "fraud": True,


                "reason":
                "Suspicious country"

            }



        return {


            "fraud": False

        }







    @staticmethod
    def run_all_rules(transaction):


        results = []



        checks = [


            FraudRules.check_amount(transaction),


            FraudRules.check_frequency(transaction),


            FraudRules.check_country(transaction)

        ]




        for result in checks:


            if result["fraud"]:


                results.append(result)




        return results