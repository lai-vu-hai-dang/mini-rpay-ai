"""
Composition root.

Responsibilities:
- Create the FastAPI application.
- Wire routes, channels, receptionist, integrations, state and workers together.
- Start/stop background workers via the application lifespan.

This is the ONLY place that knows about every layer. Other modules should
not import main.py.

TODO: Create the FastAPI app during Stage 1 / Stage 3.
"""
from fastapi import FastAPI

from app.routes.health import router as health_router
from app.routes.telnyx import router as telnyx_router

app = FastAPI(
    title="Mini RPay AI",
    description="AI Receiptionist Architecture Learning Project",
    version="0.1.0",
)

app.include_router(health_router)
app.include_router(telnyx_router)