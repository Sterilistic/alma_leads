"""
Lead model for database
"""
from sqlalchemy import Column, String, DateTime, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
import enum

from app.core.database import Base

class LeadState(enum.Enum):
    """Lead state enumeration with enhanced functionality"""
    PENDING = "PENDING"
    REACHED_OUT = "REACHED_OUT"
    
    def __str__(self):
        """String representation of the enum value"""
        return self.value
    
    @classmethod
    def get_all_values(cls):
        """Get all enum values as a list"""
        return [state.value for state in cls]
    
    @classmethod
    def from_string(cls, value: str):
        """Create enum from string value"""
        for state in cls:
            if state.value == value:
                return state
        raise ValueError(f"Invalid lead state: {value}")
    
    @classmethod
    def get_display_name(cls, state):
        """Get human-readable display name for a state"""
        display_names = {
            cls.PENDING: "Pending",
            cls.REACHED_OUT: "Reached Out"
        }
        return display_names.get(state, state.value)
    
    @classmethod
    def get_description(cls, state):
        """Get description for a state"""
        descriptions = {
            cls.PENDING: "Lead is waiting for attorney contact",
            cls.REACHED_OUT: "Attorney has contacted the lead"
        }
        return descriptions.get(state, "")
    
    @classmethod
    def get_next_states(cls, current_state):
        """Get possible next states from current state"""
        transitions = {
            cls.PENDING: [cls.REACHED_OUT],
            cls.REACHED_OUT: [cls.PENDING]
        }
        return transitions.get(current_state, [])
    
    @classmethod
    def is_valid_transition(cls, from_state, to_state):
        """Check if transition from one state to another is valid"""
        return to_state in cls.get_next_states(from_state)

class Lead(Base):
    __tablename__ = "leads"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    resume_path = Column(String(500), nullable=False)
    state = Column(Enum(LeadState), default=LeadState.PENDING, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
