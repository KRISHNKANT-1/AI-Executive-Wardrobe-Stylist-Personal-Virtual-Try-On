import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, ForeignKey, Numeric, ARRAY, Boolean, Integer, Text, Date
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from app.infrastructure.db.session import Base

class OutfitORM(Base):
    __tablename__ = "outfits"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    occasion_id = Column(UUID(as_uuid=True), ForeignKey("occasions.id", ondelete="CASCADE"), nullable=False)
    item_ids = Column(ARRAY(UUID(as_uuid=True)), nullable=False)
    overall_score = Column(Numeric(4, 3), nullable=False)
    score_components = Column(JSONB, nullable=False)
    explanation = Column(JSONB, nullable=False)
    lane = Column(String(30), nullable=False)
    model_version = Column(String(50), nullable=False, default="v1.0.0")
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    occasion = relationship("OccasionORM", back_populates="outfits")
    saved_looks = relationship("SavedLookORM", back_populates="outfit", cascade="all, delete-orphan")
    tryon_requests = relationship("TryOnRequestORM", back_populates="outfit", cascade="all, delete-orphan")

class SavedLookORM(Base):
    __tablename__ = "saved_looks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    outfit_id = Column(UUID(as_uuid=True), ForeignKey("outfits.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(100), nullable=True)
    is_favorite = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    outfit = relationship("OutfitORM", back_populates="saved_looks")
    wear_events = relationship("WearEventORM", back_populates="saved_look", cascade="all, delete-orphan")

class WearEventORM(Base):
    __tablename__ = "wear_events"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    saved_look_id = Column(UUID(as_uuid=True), ForeignKey("saved_looks.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    worn_date = Column(Date, nullable=False)
    audience_key = Column(String(100), nullable=True)
    rating = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    saved_look = relationship("SavedLookORM", back_populates="wear_events")
