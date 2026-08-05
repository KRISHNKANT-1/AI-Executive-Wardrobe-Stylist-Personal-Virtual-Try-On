import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Numeric, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.infrastructure.db.session import Base

class UserORM(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=True)
    google_id = Column(String(255), unique=True, nullable=True)
    locale = Column(String(10), default="en_IN")
    timezone = Column(String(50), default="Asia/Kolkata")
    plan_tier = Column(String(20), default="FREE")
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    consents = relationship("ConsentORM", back_populates="user", cascade="all, delete-orphan")
    style_profile = relationship("StyleProfileORM", back_populates="user", uselist=False, cascade="all, delete-orphan")
    body_profile = relationship("BodyProfileORM", back_populates="user", uselist=False, cascade="all, delete-orphan")
    wardrobe_items = relationship("WardrobeItemORM", back_populates="user", cascade="all, delete-orphan")
    occasions = relationship("OccasionORM", back_populates="user", cascade="all, delete-orphan")

class ConsentORM(Base):
    __tablename__ = "consents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    purpose = Column(String(50), nullable=False)
    granted = Column(Boolean, nullable=False)
    policy_version = Column(String(20), nullable=False)
    timestamp = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    user = relationship("UserORM", back_populates="consents")

class StyleProfileORM(Base):
    __tablename__ = "style_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    style_expression = Column(String(50), default="androgynous")
    formality_preference = Column(String(50), default="business_casual")
    preferred_fit = Column(String(50), default="tailored")
    climate_preference = Column(String(50), default="warm")
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    user = relationship("UserORM", back_populates="style_profile")

class BodyProfileORM(Base):
    __tablename__ = "body_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    height_cm = Column(Numeric(5, 2), nullable=True)
    build_descriptor = Column(String(50), nullable=True)
    undertone = Column(String(30), nullable=True)
    encrypted_measurements = Column(Text, nullable=True)
    user_confirmed = Column(Boolean, default=False)
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    user = relationship("UserORM", back_populates="body_profile")
