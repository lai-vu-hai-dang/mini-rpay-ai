"""
Health check route.

Responsibilities:
- Expose a liveness endpoint for local development.

TODO: Implement during Stage 1 as the first FastAPI route.
"""
from fastapi import APIRouter

router = APIRouter(
    tags=["Health"],
)

@router.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "mini-rpay-ai"
    }

# Lesson 01 - Create endpoint /info
@router.get("/info")
def get_info() -> dict[str, str]:
    return {
        "name": "Mini RPay AI",
        "architecture": "Layered Monolith",
        "mode": "mock"
    }