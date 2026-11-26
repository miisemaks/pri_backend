from fastapi import APIRouter, status

from app.api.v1.deps import RegionServiceDep
from app.schemas.region import RegionRead
from typing import List

router = APIRouter()

@router.get('/',
    response_model=List[RegionRead],
    status_code=status.HTTP_200_OK,
    summary="Получение списка региона"
)
async def get_regions(service: RegionServiceDep) -> List[RegionRead]: 
    regions = await service.get_all_regions()
    return regions

@router.post('/',
    response_model=RegionRead,
    status_code=status.HTTP_201_CREATED,
    summary="Создание региона",
    description="Временное создание региона"         
)
async def create_region(service: RegionServiceDep, name: str) -> RegionRead:
    region = await service.create_region(name=name)
    return region