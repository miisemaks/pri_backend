import uuid

from fastapi import APIRouter, status

from app.api.v1.deps import LocationServiceDep
from app.schemas.location import LocationCreate, LocationRead
from typing import List, Optional

router = APIRouter()

@router.post(
    '/location',
    response_model=LocationRead,
    status_code=status.HTTP_201_CREATED,
    summary="Добавление города",
    description="Временное добавление"
)
async def create_location(service: LocationServiceDep, payload: LocationCreate) -> LocationRead:
    location = await service.create_location(payload)
    return location
    

@router.get('/locations', 
    response_model=List[LocationRead],
    status_code=status.HTTP_200_OK,
    summary="Получение списка городов и нас пунктов"
)
async def get_locations(service: LocationServiceDep, region_id: Optional[uuid.UUID] = None) -> List[LocationRead]:
    locations = await service.get_locations( region_id=region_id)
    return locations