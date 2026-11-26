from app.api.v1.endpoints.users import router as users_router
from app.api.v1.endpoints.location import router as locations_router
from app.api.v1.endpoints.region import router as regions_router

__all__ = [
    'users_router', 
    'locations_router',
    'regions_router'
]