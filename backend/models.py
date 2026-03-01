from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, DateTime, Enum, Text
from sqlalchemy.orm import relationship
import enum
from datetime import datetime, timezone

from database import Base

class SubscriptionTier(str, enum.Enum):
    FREE = "free"
    PRO = "pro"
    PREMIUM = "premium"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
    subscription_tier = Column(Enum(SubscriptionTier), default=SubscriptionTier.FREE)
    xp = Column(Integer, default=0)
    streak = Column(Integer, default=0)
    full_name = Column(String, nullable=True)
    cpf = Column(String, nullable=True)
    subscription_expires_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    progress = relationship("Progress", back_populates="user")

class Module(Base):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    abbreviation = Column(String, default="PY")
    description = Column(String)
    order = Column(Integer)
    required_tier = Column(String, default="free") # free, pro, premium
    is_premium = Column(Boolean, default=False) # Keep for simpler legacy checks
    
    lessons = relationship("Lesson", back_populates="module")

class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text)
    starter_code = Column(Text)
    expected_output = Column(String)
    xp_reward = Column(Integer, default=10)
    order = Column(Integer)
    module_id = Column(Integer, ForeignKey("modules.id"))

    module = relationship("Module", back_populates="lessons")

    @property
    def module_abbreviation(self):
        return self.module.abbreviation if self.module else "PY"

    progress = relationship("Progress", back_populates="lesson")

class Progress(Base):
    __tablename__ = "progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    lesson_id = Column(Integer, ForeignKey("lessons.id"))
    completed_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    code_submitted = Column(Text)

    user = relationship("User", back_populates="progress")
    lesson = relationship("Lesson", back_populates="progress")

class ProjectProgress(Base):
    __tablename__ = "project_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    project_id = Column(String, index=True) # e.g., 'imc', 'password'
    completed_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    xp_rewarded = Column(Integer)

    user = relationship("User")

class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    xp_reward = Column(Integer, default=50)

    questions = relationship("Question", back_populates="quiz")
    progress = relationship("QuizProgress", back_populates="quiz")

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"))
    text = Column(Text)
    options = Column(Text) # JSON string: ["Opção A", "Opção B", ... ]
    correct_option = Column(Integer) # Index (0, 1, 2...)

    quiz = relationship("Quiz", back_populates="questions")

class QuizProgress(Base):
    __tablename__ = "quiz_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    quiz_id = Column(Integer, ForeignKey("quizzes.id"))
    completed_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User")
    quiz = relationship("Quiz", back_populates="progress")

class Certificate(Base):
    __tablename__ = "certificates"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    module_id = Column(Integer, ForeignKey("modules.id"))
    status = Column(String, default="pending") # pending, approved, denied
    full_name_at_issuance = Column(String)
    cpf_at_issuance = Column(String)
    requested_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    issued_at = Column(DateTime, nullable=True)

    user = relationship("User")
    module = relationship("Module")
