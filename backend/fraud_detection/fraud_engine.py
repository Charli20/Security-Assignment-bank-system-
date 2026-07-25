# fraud_detection/fraud_engine.py


from backend.fraud_detection.fraud_rules import FraudRules
from backend.fraud_detection.risk_score import RiskScore
from backend.fraud_detection.anomaly_detection import AnomalyDetection



class FraudEngine:



    def __init__(self):


        self.anomaly_detector = AnomalyDetection()





    def check_transaction(
        self,
        transaction
    ):



        # -------------------------
        # Rule Based Detection
        # -------------------------

        rule_results = (

            FraudRules
            .run_all_rules(

                transaction

            )

        )



        # -------------------------
        # Anomaly Detection
        # -------------------------

        anomaly_result = (

            self.anomaly_detector
            .predict(

                transaction

            )

        )



        # -------------------------
        # Risk Calculation
        # -------------------------

        risk = (

            RiskScore
            .calculate(

                rule_results,

                anomaly_result["score"]

            )

        )



        blocked = False



        # High risk transactions blocked

        if risk["level"] == "HIGH":

            blocked = True



        # Fraud anomaly detected

        if anomaly_result["fraud"]:

            blocked = True




        return {


            "blocked": blocked,


            "risk_score":
            risk["score"],


            "risk_level":
            risk["level"],


            "rule_matches":
            rule_results,


            "anomaly_result":
            anomaly_result

        }