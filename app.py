from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from model import FakeNewsModel
from fact_checker import FactChecker
from risk_engine import RiskEngine

# ------------------ INIT ------------------
app = FastAPI()

# Enable CORS (important for deployment)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load components
model = FakeNewsModel()
model.load()

fact_checker = FactChecker()
risk_engine = RiskEngine()

# ------------------ SCHEMA ------------------
class InputText(BaseModel):
    text: str

# ------------------ ROUTES ------------------

@app.get("/")
def home():
    return {"message": "AI Disinformation Detection API Running"}

@app.get("/health")
def health():
    return {"status": "OK"}

@app.post("/analyze")
def analyze_text(input: InputText):
    try:
        text = input.text

        # ML prediction
        prediction = model.predict(text)
        proba = model.predict_proba(text)[1]

        # Fact checking
        fact_result = fact_checker.verify_claim(text)

        # Risk scoring
        risk_score = risk_engine.calculate_risk(
            prediction,
            proba,
            fact_result['score']
        )

        return {
            "text": text,
            "fake_news_prediction": int(prediction),
            "confidence": float(proba),
            "fact_check": fact_result,
            "risk_score": float(risk_score)
        }

    except Exception as e:
        print("ERROR:", e)
        return {
            "error": str(e)
        }