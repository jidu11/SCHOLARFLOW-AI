
from fastapi import FastAPI

from app.api.v1.endpoints import research


app = FastAPI(
    title="SCHOLARFLOW AI",
    description="University Agentic Intelligence System",
    version="0.1.0",
)


# Register API routers

app.include_router(
    research.router,
    prefix="/api/v1/research",
    tags=["Research"],
)


@app.get("/")
async def root():

    return {
        "application": "SCHOLARFLOW AI",
        "version": "0.1.0",
        "message": "Welcome to SCHOLARFLOW AI",
        "status": "running",
    }


@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "application": "SCHOLARFLOW AI",
    }


@app.get("/api/v1/system/info")
async def system_info():

    return {
        "application": "SCHOLARFLOW AI",
        "version": "0.1.0",
        "architecture": "Modular Monolith",
        "deployment": "Cloud-first with local deployment support",
    }
 