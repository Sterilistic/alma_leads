"""
Main API router
"""
from fastapi import APIRouter
from app.api.v1.endpoints import public, internal, auth

api_router = APIRouter()

# Public endpoints (no authentication required)
api_router.include_router(public.router, prefix="/public", tags=["public"])

# Internal endpoints (authentication required)
api_router.include_router(internal.router, prefix="/internal", tags=["internal"])

# Authentication endpoints
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
