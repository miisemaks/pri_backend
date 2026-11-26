import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictError
from app.models.region import Region
from app.repositories.region import RegionRepository
from typing import List


class RegionService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repo = RegionRepository(session)

    async def get_all_regions(self) -> List[Region]:
        regions = await self.repo.get_all_regions()
        return regions
    
    async def create_region(self, name: str) -> Region:
        if await self.repo.get_region_by_name(name):
            raise ConflictError('Регион с таким названием уже существует')
        region = Region(name=name)
        self.session.add(region)
        await self.session.commit()
        return region