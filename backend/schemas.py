from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from models import SubscriptionTier

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool
    is_admin: bool
    subscription_tier: SubscriptionTier
    xp: int
    streak: int
    full_name: Optional[str] = None
    cpf: Optional[str] = None
    subscription_expires_at: Optional[datetime]
    created_at: datetime
    days_remaining: Optional[int] = None

class UserIdentityUpdate(BaseModel):
    full_name: str
    cpf: str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class ModuleBase(BaseModel):
    title: str
    abbreviation: str
    description: str
    order: int
    is_premium: bool
    required_tier: str

class ModuleCreate(ModuleBase):
    pass

class ModuleUpdate(BaseModel):
    title: Optional[str] = None
    abbreviation: Optional[str] = None
    description: Optional[str] = None
    order: Optional[int] = None
    is_premium: Optional[bool] = None
    required_tier: Optional[str] = None

class ModuleResponse(ModuleBase):
    id: int

    class Config:
        from_attributes = True

class LessonBase(BaseModel):
    title: str
    content: str
    starter_code: str
    expected_output: str
    xp_reward: int
    order: int
    module_id: int

class LessonResponse(LessonBase):
    id: int
    module_abbreviation: Optional[str] = None
    
    class Config:
        from_attributes = True

class ProgressBase(BaseModel):
    user_id: int
    lesson_id: int
    completed_at: datetime
    code_submitted: str

class ProgressResponse(ProgressBase):
    id: int

    class Config:
        from_attributes = True

class PaymentRequest(BaseModel):
    tier: str # PRO or PREMIUM

class ProjectCompleteRequest(BaseModel):
    project_id: str
    xp_reward: int

class QuestionResponse(BaseModel):
    id: int
    text: str
    options: str # JSON string

    class Config:
        from_attributes = True

class QuizResponse(BaseModel):
    id: int
    title: str
    description: str
    xp_reward: int

    class Config:
        from_attributes = True

class QuizDetailResponse(QuizResponse):
    questions: List[QuestionResponse]

class QuizSubmitRequest(BaseModel):
    answers: List[int] # List of chosen option indices

class CodeExecutionRequest(BaseModel):
    code: str

class CertificateResponse(BaseModel):
    id: int
    user_id: int
    module_id: int
    status: str
    full_name_at_issuance: Optional[str] = None
    cpf_at_issuance: Optional[str] = None
    requested_at: datetime
    issued_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class CertificateApproveRequest(BaseModel):
    id: int
    approve: bool # True for approved, False for denied
