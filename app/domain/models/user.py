from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List
import uuid

@dataclass
class Consent:
    id: uuid.UUID
    user_id: uuid.UUID
    purpose: str
    granted: bool
    policy_version: str
    timestamp: datetime

@dataclass
class StyleProfile:
    id: uuid.UUID
    user_id: uuid.UUID
    style_expression: str = "androgynous"
    formality_preference: str = "business_casual"
    preferred_fit: str = "tailored"
    climate_preference: str = "warm"

@dataclass
class BodyProfile:
    id: uuid.UUID
    user_id: uuid.UUID
    height_cm: Optional[float] = None
    build_descriptor: Optional[str] = None
    undertone: Optional[str] = None
    encrypted_measurements: Optional[str] = None
    user_confirmed: bool = False

@dataclass
class User:
    id: uuid.UUID
    email: str
    locale: str = "en_IN"
    timezone: str = "Asia/Kolkata"
    plan_tier: str = "FREE"
    created_at: Optional[datetime] = None
    style_profile: Optional[StyleProfile] = None
    body_profile: Optional[BodyProfile] = None
    consents: List[Consent] = field(default_factory=list)
