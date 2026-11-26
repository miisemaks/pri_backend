import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictError, NotFoundError
from app.models.location import Location
from app.schemas.location import LocationCreate
from app.repositories.location import LocationRepository
from app.repositories.region import RegionRepository
from typing import Optional, List

class LocationService:
    def __init__(
            self, 
            session: AsyncSession, 
            location_repo: LocationRepository, 
            region_repo: RegionRepository
        ):
        self.session = session
        self.location_repo = location_repo
        self.region_repo = region_repo

    async def create_location(self, data: LocationCreate) -> Location:
        region = await self.region_repo.get_by_id(data.region_id)
        if region is None:
            raise NotFoundError("Регион не найден")

        location = await self.location_repo.create_location(
            name=data.name, 
            settlement_type=data.settlement_type, 
            region_id=data.region_id
        ) 
        self.session.add(location)
        await self.session.commit()
        return location
    
    async def get_locations(self, region_id: Optional[uuid.UUID]) -> List[Location]:
        locations = await self.location_repo.get_all_locations(region_id=region_id)
        return locations
