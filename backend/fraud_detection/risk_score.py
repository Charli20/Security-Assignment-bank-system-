# fraud_detection/risk_score.py



class RiskScore:



    @staticmethod
    def calculate(
        rule_results,
        anomaly_score
    ):



        score = 0



        # -------------------------
        # Rule based score
        # -------------------------

        score += len(rule_results) * 20



        # -------------------------
        # Anomaly score
        # -------------------------

        score += anomaly_score * 50




        # Maximum limit

        if score > 100:

            score = 100





        # Risk level

        if score >= 70:


            level = "HIGH"



        elif score >= 40:


            level = "MEDIUM"



        else:


            level = "LOW"





        return {


            "score": round(score,2),


            "level": level

        }