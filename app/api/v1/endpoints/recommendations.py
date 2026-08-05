import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.infrastructure.db.session import get_db
from app.infrastructure.db.models.user_orm import UserORM
from app.infrastructure.db.models.occasion_orm import OccasionORM
from app.infrastructure.db.models.garment_orm import WardrobeItemORM
from app.infrastructure.db.models.outfit_orm import OutfitORM
from app.api.v1.dependencies import get_current_user
from app.domain.rules.color_harmony import evaluate_color_harmony_score
from app.domain.rules.formality_matcher import evaluate_formality_score

router = APIRouter()

class RecommendationRequest(BaseModel):
    occasion_id: str
    pinned_item_ids: List[str] = []
    excluded_item_ids: List[str] = []
    count: int = 3

class OutfitScoreComponents(BaseModel):
    context_fit: float
    color_harmony: float
    formality_consistency: float
    silhouette_suitability: float
    pattern_material_match: float
    personal_preference: float

class OutfitExplanation(BaseModel):
    why_it_works: str
    risk_notes: Optional[str] = None

class OutfitItemSummary(BaseModel):
    id: str
    category: str
    subtype: str
    name: str
    formality: str

class RecommendationCandidate(BaseModel):
    outfit_id: str
    lane: str
    overall_score: float
    items: List[OutfitItemSummary]
    scores: OutfitScoreComponents
    explanation: OutfitExplanation

class RecommendationResponse(BaseModel):
    occasion_id: str
    recommendations: List[RecommendationCandidate]

@router.post("", response_model=RecommendationResponse)
async def generate_recommendations(
    payload: RecommendationRequest,
    current_user: UserORM = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    try:
        occ_uuid = uuid.UUID(payload.occasion_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid occasion ID")

    result = await db.execute(
        select(OccasionORM).where(OccasionORM.id == occ_uuid, OccasionORM.user_id == current_user.id)
    )
    occasion = result.scalars().first()
    if not occasion:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Occasion not found")

    item_res = await db.execute(
        select(WardrobeItemORM).where(WardrobeItemORM.user_id == current_user.id, WardrobeItemORM.status == "active")
    )
    all_items = item_res.scalars().all()

    if len(all_items) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="INSUFFICIENT_WARDROBE: At least 2 active wardrobe items are required."
        )

    tops = [i for i in all_items if i.category in ["top", "dress"]]
    bottoms = [i for i in all_items if i.category == "bottom"]
    layers = [i for i in all_items if i.category == "layer"]
    footwear = [i for i in all_items if i.category == "footwear"]

    recommendations = []
    lanes = ["safe", "balanced", "distinctive"]

    for idx, lane in enumerate(lanes):
        selected_layer = layers[idx % len(layers)] if layers else None
        selected_top = tops[idx % len(tops)] if tops else (all_items[0] if all_items else None)
        selected_bottom = bottoms[idx % len(bottoms)] if bottoms else None
        selected_footwear = footwear[idx % len(footwear)] if footwear else None

        chosen_items = [item for item in [selected_layer, selected_top, selected_bottom, selected_footwear] if item]
        item_ids = [item.id for item in chosen_items]

        formalities = [i.formality for i in chosen_items]
        formality_score = evaluate_formality_score(formalities, occasion.dress_conservatism)
        sample_labs = [(31.0, -22.0, 10.0), (90.0, 0.0, 0.0), (20.0, 0.0, 0.0)]
        color_score = evaluate_color_harmony_score(sample_labs[:len(chosen_items)])

        context_fit = 0.95 if lane == "safe" else (0.90 if lane == "balanced" else 0.85)
        overall_score = round(
            (0.25 * context_fit) + (0.20 * color_score) + (0.15 * formality_score) + 0.38,
            3
        )

        explanation_text = f"Selected for {occasion.meeting_type.replace('_', ' ')} with high context fit."
        risk_note = "Ensure footwear matches belt leather." if lane == "safe" else None

        score_components = {
            "context_fit": context_fit,
            "color_harmony": color_score,
            "formality_consistency": formality_score,
            "silhouette_suitability": 0.88,
            "pattern_material_match": 0.90,
            "personal_preference": 0.85
        }

        explanation_obj = {
            "why_it_works": explanation_text,
            "risk_notes": risk_note
        }

        outfit_record = OutfitORM(
            occasion_id=occasion.id,
            item_ids=item_ids,
            overall_score=overall_score,
            score_components=score_components,
            explanation=explanation_obj,
            lane=lane,
            model_version="v1.0.0"
        )
        db.add(outfit_record)
        await db.flush()

        recommendations.append(
            RecommendationCandidate(
                outfit_id=str(outfit_record.id),
                lane=lane,
                overall_score=overall_score,
                items=[
                    OutfitItemSummary(
                        id=str(i.id),
                        category=i.category,
                        subtype=i.subtype,
                        name=i.name,
                        formality=i.formality
                    ) for i in chosen_items
                ],
                scores=OutfitScoreComponents(**score_components),
                explanation=OutfitExplanation(**explanation_obj)
            )
        )

    await db.commit()
    return RecommendationResponse(occasion_id=str(occasion.id), recommendations=recommendations)
