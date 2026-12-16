from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="DevOps Practice API")

# CORS Middleware - Crucial for frontend/backend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # We will restrict this in production later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy", 
        "message": "Hello from the FastAPI backend!"
    }