class RiskEngine:
    def calculate_risk(self, prediction, probability, fact_score):
        """
        prediction: 0 (real) or 1 (fake)
        probability: model confidence (0 to 1)
        fact_score: fact-check confidence (0 to 1)
        """

        risk = 0

        # ------------------ ML COMPONENT ------------------
        # Higher probability of fake → higher risk
        risk += probability * 40

        # ------------------ FACT CHECK COMPONENT ------------------
        # Lower fact score → higher risk
        risk += (1 - fact_score) * 60

        # ------------------ FINAL ADJUSTMENT ------------------
        if prediction == 1:
            risk += 10  # boost if model flags fake

        # ------------------ NORMALIZE ------------------
        risk = min(max(risk, 0), 100)

        return round(risk, 2)