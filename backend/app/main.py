
from fastapi import FastAPI

# Crear la aplicación FastAPI
app = FastAPI(
    title="Batyuk AI Assistant",
    description="AI-powered WhatsApp assistant for e-commerce",
    version="1.0.0"
)


# Endpoint principal
@app.get("/")
async def root():
    return {
        "message": "Welcome to Batyuk AI Assistant!",
        "status": "running"
    }


# Endpoint para comprobar el estado del servidor
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "project": "Batyuk AI Assistant",
        "version": "1.0.0"
    }
