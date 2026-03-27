class FactChecker:
    def __init__(self):
        # Known TRUE facts
        self.true_facts = [
            "india has the largest population",
            "india is the most populous country",
            "earth revolves around the sun",
            "vaccines are safe",
            "climate change is real",
            "water boils at 100 degrees"
        ]

        # Known FALSE / misleading claims
        self.false_facts = [
            "vaccines contain microchips",
            "aliens landed",
            "mind control",
            "5g spreads coronavirus",
            "drinking bleach cures diseases",
            "earth is flat"
        ]

    def verify_claim(self, claim):
        claim = claim.lower()

        # Check TRUE facts
        for fact in self.true_facts:
            if fact in claim:
                return {
                    "analysis": "✅ This claim is TRUE based on known verified information.",
                    "score": 0.9
                }

        # Check FALSE facts
        for fact in self.false_facts:
            if fact in claim:
                return {
                    "analysis": "❌ This claim is FALSE and potentially misleading.",
                    "score": 0.2
                }

        # Default case
        return {
            "analysis": "⚠️ This claim is uncertain and requires further verification.",
            "score": 0.5
        }