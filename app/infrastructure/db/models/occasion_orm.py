import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, ForeignKey, Numeric, ARRAY
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.infrastructure.db.session import Base

class OccasionORM(Base):
    __tablename__ = "occasions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(100), nullable=False)
    occasion_date = Column(DateTime(timezone=True), nullable=False)
    meeting_type = Column(String(50), nullable=False)
    audience_seniority = Column(String(50), nullable=False)
    dress_conservatism = Column(String(50), nullable=False)
    desired_impression_primary = Column(String(50), nullable=False)
    desired_impression_secondary = Column(String(50), nullable=True)
    temperature_c = Column(Numeric(4, 1), nullable=True)
    pinned_item_ids = Column(ARRAY(UUID(as_uuid=True)), default=[])
    excluded_item_ids = Column(ARRAY(UUID(as_uuid=True)), default=[])
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    user = relationship("UserORM", back_populates="occasions")
    outfits = relationship("OutfitORM", back_populates="occasion", cascade="all, delete-orphan")
