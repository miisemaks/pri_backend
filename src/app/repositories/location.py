from sqlalchemy import or_, select
from typing import Optional, Sequence
from uuid import UUID

from app.models.location import Location
from app.repositories.base import BaseRepository
from app.models.settlementtype import SettlementType

class LocationRepository(BaseRepository[Location]):
    model = Location

    async def get_all_locations(self, region_id: Optional[UUID] = None) -> Sequence[Location]:
        query = select(Location)
        if region_id is not None:
            query = query.where(Location.region_id == region_id)
        result = await self.session.execute(query)
        return result.scalars().all()
    
    async def create_location(self, name: str, settlement_type: SettlementType, region_id: UUID) -> Location:
        location = Location(name=name, settlement_type=settlement_type, region_id=region_id)
        self.session.add(location)
        await self.session.flush()
        return location