import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="OTS TEAM Funnel API", version="1.1.0")
origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin, "http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["Content-Type", "Authorization"],
)

@app.get("/health")
def health():
    return {"status": "ok", "service": "ots-team-api"}

@app.get("/api/config")
def config():
    return {
        "brand": "OTS TEAM",
        "product": "Воронка продаж",
        "country": "KG",
        "currency": "KGS",
        "languages": ["ru", "ky"],
        "stages": ["FD", "RD1", "RD2", "RD3", "RD4", "RD5"],
        "mode": "transparent_educational_presentation"
    }
