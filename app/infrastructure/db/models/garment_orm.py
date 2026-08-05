import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Numeric, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector
from app.infrastructure.db.session import Base

class WardrobeItemORM(Base):
    __tablename__ = "wardrobe_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    category = Column(String(50), nullable=False)
    subtype = Column(String(50), nullable=False)
    name = Column(String(100), nullable=False)
    brand = Column(String(100), nullable=True)
    size_label = Column(String(20), nullable=True)
    formality = Column(String(50), nullable=False)
    pattern = Column(String(50), default="solid")
    material_family = Column(String(50), default="wool")
    silhouette = Column(String(50), default="structured")
    season = Column(String(30), default="all_season")
    status = Column(String(30), default="active")
    wear_count = Column(Integer, default=0)
    embedding = Column(Vector(512), nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    user = relationship("UserORM", back_populates="wardrobe_items")
    images = relationship("ItemImageORM", back_populates="item", cascade="all, delete-orphan")
    color_profile = relationship("ColorProfileORM", back_populates="item", uselist=False, cascade="all, delete-orphan")

class ItemImageORM(Base):
    __tablename__ = "item_images"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    item_id = Column(UUID(as_uuid=True), ForeignKey("wardrobe_items.id", ondelete="CASCADE"), nullable=False)
    raw_s3_key = Column(String(512), nullable=False)
    corrected_s3_key = Column(String(512), nullable=True)
    cutout_s3_key = Column(String(512), nullable=True)
    image_hash = Column(String(64), nullable=True)
    retention_class = Column(String(30), default="STANDARD")
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    item = relationship("WardrobeItemORM", back_populates="images")

class ColorProfileORM(Base):
    __tablename__ = "color_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    item_id = Column(UUID(as_uuid=True), ForeignKey("wardrobe_items.id", ondelete="CASCADE"), unique=True, nullable=False)
    dominant_lab_l = Column(Numeric(5, 2), nullable=False)
    dominant_lab_a = Column(Numeric(5, 2), nullable=False)
    dominant_lab_b = Column(Numeric(5, 2), nullable=False)
    secondary_lab_l = Column(Numeric(5, 2), nullable=True)
    secondary_lab_a = Column(Numeric(5, 2), nullable=True)
    secondary_lab_b = Column(Numeric(5, 2), nullable=True)
    semantic_family = Column(String(50), nullable=False)
    semantic_shade = Column(String(50), nullable=False)
    color_temperature = Column(String(30), default="neutral")
    chroma = Column(String(30), default="medium")
    confidence = Column(Numeric(3, 2), nullable=False)
    calibration_mode = Column(String(30), nullable=False)
    delta_e_uncertainty = Column(Numeric(4, 2), default=0.00)
    user_confirmed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    item = relationship("WardrobeItemORM", back_populates="color_profile")
