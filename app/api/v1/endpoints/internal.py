"""
Internal API endpoints for lead management (authentication required)
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from typing import List, Optional
from uuid import UUID
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from app.core.database import get_db
from app.core.security import verify_token
from app.models.lead import Lead, LeadState
from app.schemas.lead import LeadResponse, LeadUpdate, LeadListResponse

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/login")
limiter = Limiter(key_func=get_remote_address)

def get_current_user(token: str = Depends(oauth2_scheme)):
    """Dependency to get current authenticated user"""
    return verify_token(token)

@router.get("/leads", response_model=LeadListResponse)
@limiter.limit("60/minute")
async def list_leads(
    request: Request,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    state: Optional[LeadState] = None,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    List all leads (internal endpoint - authentication required)
    This is used by attorneys to view all leads
    """
    query = db.query(Lead)
    
    if state:
        query = query.filter(Lead.state == state)
    
    total = query.count()
    leads = query.offset((page - 1) * size).limit(size).all()
    
    return LeadListResponse(
        leads=leads,
        total=total,
        page=page,
        size=size
    )

@router.get("/leads/{lead_id}", response_model=LeadResponse)
@limiter.limit("60/minute")
async def get_lead_internal(
    request: Request,
    lead_id: UUID,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Get a specific lead (internal endpoint - authentication required)
    This is used by attorneys to view lead details
    """
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead

@router.put("/leads/{lead_id}/state", response_model=LeadResponse)
@limiter.limit("30/minute")
async def update_lead_state(
    request: Request,
    lead_id: UUID,
    lead_update: LeadUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Update lead state (internal endpoint - authentication required)
    This is used by attorneys to change lead state from PENDING to REACHED_OUT
    """
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    # Validate state transition
    if not LeadState.is_valid_transition(lead.state, lead_update.state):
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid state transition from {lead.state} to {lead_update.state}"
        )
    
    lead.state = lead_update.state
    db.commit()
    db.refresh(lead)
    
    return lead

@router.delete("/leads/{lead_id}")
@limiter.limit("20/minute")
async def delete_lead(
    request: Request,
    lead_id: UUID,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Delete a lead (internal endpoint - authentication required)
    This is used by attorneys to delete leads
    """
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    db.delete(lead)
    db.commit()
    
    return {"message": "Lead deleted successfully"}
