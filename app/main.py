
from fastapi import FastAPI
from app.api.routes import router
# Create the FastAPI application
app = FastAPI(
    title="Multi-Provider AI Gateway",
    description="A unified API gateway for Groq, Gemini and OpenRouter",
    version="1.0.0"
)

# Register API routes
app.include_router(router)

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Multi-Provider AI Gateway is running!",
        "project": "Multi-Provider AI Gateway",
        "status": "active"
    }


# Health check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "AI Gateway"
    }
