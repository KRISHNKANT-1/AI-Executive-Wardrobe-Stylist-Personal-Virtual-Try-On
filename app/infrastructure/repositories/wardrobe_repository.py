import uuid
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.domain.interfaces.repositories import IWardrobeRepository
from app.domain.models.garment import WardrobeItem
from app.infrastructure.db.models.garment_orm import WardrobeItemORM

class WardrobeRepository(IWardrobeRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, item_id: uuid.UUID) -> Optional[WardrobeItem]:
        res = await self.db.execute(select(WardrobeItemORM).where(WardrobeItemORM.id == item_id))
        orm = res.scalars().first()
        if not orm:
            return None
        return WardrobeItem(
            id=orm.id,
            user_id=orm.user_id,
            category=orm.category,
            subtype=orm.subtype,
            name=orm.name,
            formality=orm.formality,
            brand=orm.brand,
            size_label=orm.size_label,
            pattern=orm.pattern,
            material_family=orm.material_family,
            season=orm.season,
            status=orm.status,
            wear_count=orm.wear_count
        )

    async def list_by_user(self, user_id: uuid.UUID, category: Optional[str] = None) -> List[WardrobeItem]:
        query = select(WardrobeItemORM).where(WardrobeItemORM.user_id == user_id, WardrobeItemORM.status == "active")
        if category:
            query = query.where(WardrobeItemORM.category == category)
        res = await self.db.execute(query)
        orms = res.scalars().all()
        return [
            WardrobeItem(
                id=o.id,
                user_id=o.user_id,
                category=o.category,
                subtype=o.subtype,
                name=o.name,
                formality=o.formality,
                brand=o.brand,
                size_label=o.size_label,
                pattern=o.pattern,
                material_family=o.material_family,
                season=o.season,
                status=o.status,
                wear_count=o.wear_count
            ) for o in orms
        ]

    async def save(self, item: WardrobeItem) -> WardrobeItem:
        orm = WardrobeItemORM(
            id=item.id,
            user_id=item.user_id,
            category=item.category,
            subtype=item.subtype,
            name=item.name,
            formality=item.formality,
            brand=item.brand,
            size_label=item.size_label,
            pattern=item.pattern,
            material_family=item.material_family,
            season=item.season,
            status=item.status,
            wear_count=item.wear_count
        )
        self.db.add(orm)
        await self.db.commit()
        return item
