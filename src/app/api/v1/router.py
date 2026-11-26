from fastapi import APIRouter

from app.api.v1.endpoints import users_router, locations_router, regions_router
from app.api.v1.endpoints.users import router as users

api_router = APIRouter()
api_router.include_router(users_router, prefix="/users", tags=["users"])
api_router.include_router(locations_router, prefix="/locations", tags=["locations"])
api_router.include_router(regions_router, prefix="/regions", tags=["regions"])