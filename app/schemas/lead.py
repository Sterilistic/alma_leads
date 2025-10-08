"""
Pydantic schemas for Lead API
"""
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID
from app.models.lead import LeadState

class LeadBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr

class LeadCreate(LeadBase):
    pass

class LeadUpdate(BaseModel):
    state: LeadState

class LeadResponse(LeadBase):
    id: UUID
    resume_path: str
    state: LeadState
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class LeadListResponse(BaseModel):
    leads: list[LeadResponse]
    total: int
    page: int
    size: int
