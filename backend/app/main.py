from fastapi import FastAPI

from backend.app.routes.chat import router as chat_router


app = FastAPI(
    title="Batyuk AI Assistant",
    description="AI-powered WhatsApp assistant for e-commerce",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Batyuk AI Assistant!",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "project": "Batyuk AI Assistant",
        "version": "1.0.0"
    }


# Register chat routes
app.include_router(chat_router)