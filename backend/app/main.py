from fastapi import FastAPI

app = FastAPI(
    title="ResearchGPT API",
    description="Backend API for the ResearchGPT autonomous research assistant",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to ResearchGPT API"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ResearchGPT"
    }
