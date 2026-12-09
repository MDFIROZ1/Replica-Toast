
from fastapi import FastAPI

app = FastAPI(
    title="Replica-Toast API",
    description="Restaurant management and ordering platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Replica-Toast!",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "Replica-Toast"
    }

@app.get("/restaurants")
def get_restaurants():
    return {
        "restaurants": [],
        "message": "Restaurant management API is ready"
    }
