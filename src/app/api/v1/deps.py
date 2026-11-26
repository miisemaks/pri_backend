from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.services.user import UserService
from app.services.location import LocationService
from app.services.region import RegionService

from app.repositories.location import LocationRepository
from app.repositories.region import RegionRepository

async def get_user_service(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> AsyncGenerator[UserService, None]:
    yield UserService(session)

async def get_location_repo(
    session: Annotated[AsyncSession, Depends(get_db)]
) -> LocationRepository:
    return LocationRepository(session)

async def get_region_repo(
    session: Annotated[AsyncSession, Depends(get_db)]
) -> RegionRepository:
    return RegionRepository(session)

async def get_location_service(
        session: Annotated[AsyncSession, Depends(get_db)],
        location_repo: Annotated[LocationRepository, Depends(get_location_repo)],
        region_repo: Annotated[RegionRepository, Depends(get_region_repo)]
) -> AsyncGenerator[LocationService, None]:
    yield LocationService(session=session, location_repo=location_repo, region_repo=region_repo)

async def get_region_service(
        session: Annotated[AsyncSession, Depends(get_db)],
) -> AsyncGenerator[RegionService, None]:
    yield RegionService(session)



UserServiceDep = Annotated[UserService, Depends(get_user_service)]

LocationServiceDep = Annotated[LocationService, Depends(get_location_service)]

RegionServiceDep = Annotated[RegionService, Depends(get_region_service)]