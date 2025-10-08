"""
Public API endpoints for lead submission (no authentication required)
"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form, Request
from sqlalchemy.orm import Session
from uuid import UUID
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from app.core.database import get_db
from app.models.lead import Lead, LeadState
from app.schemas.lead import LeadResponse
from app.services.file_service import file_service
from app.services.email_service import email_service

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.post("/leads", response_model=LeadResponse, status_code=status.HTTP_201_CREATED)
@limiter.limit("5/minute")
async def create_lead(
    request: Request,
    first_name: str = Form(...),
    last_name: str = Form(...),
    email: str = Form(...),
    resume: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Create a new lead (public endpoint - no authentication required)
    This is the endpoint that prospects use to submit their information
    """
    try:
        # Validate file type
        if not resume.filename:
            raise HTTPException(status_code=400, detail="No file provided")
        
        file_extension = resume.filename.split('.')[-1].lower()
        if file_extension not in ['pdf', 'doc', 'docx']:
            raise HTTPException(
                status_code=400, 
                detail="Invalid file type. Allowed types: .pdf, .doc, .docx"
            )
        
        # Save uploaded resume
        resume_path = await file_service.save_file(resume)
        
        # Create lead in database
        db_lead = Lead(
            first_name=first_name,
            last_name=last_name,
            email=email,
            resume_path=resume_path,
            state=LeadState.PENDING
        )
        
        db.add(db_lead)
        db.commit()
        db.refresh(db_lead)
        
        # Send confirmation email to prospect
        await email_service.send_prospect_confirmation(email, first_name)
        
        # Send notification to attorney
        attorney_email = "infowikkitech@gmail.com"
        lead_info = {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "resume_path": resume_path
        }
        await email_service.send_attorney_notification(attorney_email, lead_info)
        
        return db_lead
        
    except Exception as e:
        db.rollback()
        
        # Handle specific database errors
        error_message = str(e)
        if "duplicate key value violates unique constraint" in error_message and "leads_email_key" in error_message:
            raise HTTPException(
                status_code=400, 
                detail="An application with this email address already exists. Please use a different email address or contact us if you believe this is an error."
            )
        elif "duplicate key value violates unique constraint" in error_message:
            raise HTTPException(
                status_code=400, 
                detail="A record with this information already exists. Please check your details and try again."
            )
        else:
            # Generic error for other cases
            raise HTTPException(status_code=500, detail="Unable to process your application at this time. Please try again later.")

@router.get("/leads/{lead_id}", response_model=LeadResponse)
@limiter.limit("30/minute")
async def get_lead(
    request: Request,
    lead_id: UUID, 
    db: Session = Depends(get_db)
):
    """
    Get a specific lead by ID (public endpoint - no authentication required)
    This allows prospects to check the status of their submission
    """
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead
