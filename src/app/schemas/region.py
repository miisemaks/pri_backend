import uuid
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

class RegionBase(BaseModel):
    name: str = Field(default=None, max_length=255)

    created_at: datetime
    updated_at: datetime

class RegionCreate(BaseModel):
    name: str

class RegionRead(BaseModel):
    id: uuid.UUID
    name: str

    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}