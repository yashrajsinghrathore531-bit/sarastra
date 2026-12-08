from fastapi import FastAPI

app = FastAPI(
    title="Astra AI",
    description="AI-powered Astrophotography Image Processing",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Astra AI Backend is Running!"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }