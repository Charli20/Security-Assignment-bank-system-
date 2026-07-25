# fraud_detection/anomaly_detection.py


class AnomalyDetection:


    def __init__(self):

        # No ML model required
        pass



    def predict(self, transaction):


        anomaly_score = 0



        amount = transaction.get(
            "amount",
            0
        )


        country = transaction.get(
            "country",
            ""
        )


        transaction_count = transaction.get(
            "transaction_count",
            0
        )



        # -------------------------
        # Large transaction anomaly
        # -------------------------

        if amount > 300000:

            anomaly_score += 0.4



        # -------------------------
        # Suspicious country anomaly
        # -------------------------

        if country in [
            "UNKNOWN",
            "HIGH_RISK"
        ]:

            anomaly_score += 0.3



        # -------------------------
        # Transaction frequency anomaly
        # -------------------------

        if transaction_count > 5:

            anomaly_score += 0.3



        fraud_detected = False


        if anomaly_score >= 0.5:

            fraud_detected = True



        return {


            "fraud": fraud_detected,


            "score": anomaly_score

        }