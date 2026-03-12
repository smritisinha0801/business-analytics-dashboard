from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from pathlib import Path

app = FastAPI()

# CORS CONFIG

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# PATH CONFIG
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"

REVENUE_FILE = DATA_DIR / "monthly_revenue.csv"
CUSTOMERS_FILE = DATA_DIR / "top_customers.csv"
CATEGORY_FILE = DATA_DIR / "category_performance.csv"
REGION_FILE = DATA_DIR / "regional_analysis.csv"


# HELPER FUNCTION
def load_csv(file_path):
    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Data file not found: {file_path.name}"
        )

    df = pd.read_csv(file_path)
    return df.to_dict(orient="records")


# HEALTH CHECK
@app.get("/health")
def health():
    return {"status": "ok"}


# MONTHLY REVENUE
@app.get("/api/revenue")
def get_revenue():
    data = load_csv(REVENUE_FILE)
    return data


# TOP CUSTOMERS
@app.get("/api/top-customers")
def get_top_customers():
    data = load_csv(CUSTOMERS_FILE)
    return data


# CATEGORY PERFORMANCE
@app.get("/api/categories")
def get_categories():
    data = load_csv(CATEGORY_FILE)
    return data


# REGIONAL ANALYSIS
@app.get("/api/regions")
def get_regions():
    data = load_csv(REGION_FILE)
    return data


        