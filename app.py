
from fastapi import FastAPI

app = FastAPI(
    title="Secure DevSecOps API",
    description="A simple API for a DevSecOps security project",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Secure DevSecOps API",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "message": "User retrieved successfully"
    }
