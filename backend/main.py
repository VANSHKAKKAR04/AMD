"""Top-level ASGI entrypoint to make running with Uvicorn simple.

Usage from backend folder:
    uvicorn main:app --reload --host 127.0.0.1 --port 8000

Or from project root:
    uvicorn backend.main:app --reload
"""
from app.main import app  # re-export the FastAPI app

__all__ = ["app"]
