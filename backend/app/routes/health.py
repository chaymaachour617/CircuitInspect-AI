"""
Health Routes

Author : Chayma Achour
Project : CircuitInspect AI
"""

from fastapi import APIRouter

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get("")
def health():
    """
    Health check endpoint.
    """

    return {
        "status": "OK",
        "application": "CircuitInspect AI",
        "version": "1.0.0",
    }