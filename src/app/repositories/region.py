from sqlalchemy import or_, select
from typing import Sequence
from uuid import UUID

from app.models.location import Location
from app.models.region import Region
from app.repositories.base import BaseRepository
from app.models.settlementtype import SettlementType

class RegionRepository(BaseRepository[Region]):
    model = Region

    async def get_all_regions(self) -> Sequence[Region]:
        query = select(Region)
        result = await self.session.execute(query)
        return result.scalars().all()
    
    async def create_region(self, *, name: str) -> Region:
        region = Region(name=name)
        self.session.add(region)
        await self.session.flush()
        return region
    
    async def get_by_id(self, id: UUID) -> Region:
        query = select(Region).where(Region.id == id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def get_region_by_name(self, name: str) -> Region:
        query = select(Region).where(Region.name==name)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()