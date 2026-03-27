import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(BASE_DIR, "../data/sample_data.csv")

@app.get("/")
def home():
    return {"msg": "AutoCost AI Running"}

@app.get("/analyze")
def analyze():
    df = pd.read_csv(data_path)
    issues = []

    # Duplicate pricing detection
    dup = df[df.duplicated(subset=["product"], keep=False)]
    if not dup.empty:
        loss = (dup["price"].max() - dup["price"].min()) * len(dup)
        issues.append({"type": "Duplicate Pricing", "loss": int(loss)})

    # High price anomaly
    avg_price = df["price"].mean()
    high = df[df["price"] > avg_price * 1.3]
    if not high.empty:
        issues.append({"type": "Price Anomaly", "count": len(high)})

    total_loss = sum(i.get("loss",0) for i in issues)

    return {"issues": issues, "total_loss": total_loss}


@app.post("/approve")
def approve():
    return {"status": "Action Approved & Executed", "impact": "Cost Saved!"}
