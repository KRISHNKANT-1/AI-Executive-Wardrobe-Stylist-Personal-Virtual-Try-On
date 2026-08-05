import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.infrastructure.db.session import Base

class TryOnRequestORM(Base):
    __tablename__ = "tryon_requests"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    outfit_id = Column(UUID(as_uuid=True), ForeignKey("outfits.id", ondelete="CASCADE"), nullable=False)
    source_person_s3_key = Column(String(512), nullable=False)
    provider = Column(String(50), default="FASHN")
    status = Column(String(30), default="PENDING")
    consent_snapshot_id = Column(UUID(as_uuid=True), ForeignKey("consents.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    outfit = relationship("OutfitORM", back_populates="tryon_requests")
    results = relationship("TryOnResultORM", back_populates="request", cascade="all, delete-orphan")

class TryOnResultORM(Base):
    __tablename__ = "tryon_results"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    request_id = Column(UUID(as_uuid=True), ForeignKey("tryon_requests.id", ondelete="CASCADE"), nullable=False)
    result_s3_key = Column(String(512), nullable=False)
    quality_score = Column(Numeric(3, 2), nullable=True)
    identity_similarity = Column(Numeric(3, 2), nullable=True)
    garment_fidelity = Column(Numeric(3, 2), nullable=True)
    expires_at = Column(DateTime(timezone=True), nullable=True)
    report_status = Column(String(30), default="OK")
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    request = relationship("TryOnRequestORM", back_populates="results")
