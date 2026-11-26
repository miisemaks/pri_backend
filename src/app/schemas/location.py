import uuid 
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field
from app.models.settlementtype import SettlementType

class LocationBase(BaseModel):
    name: str = Field(default=None, max_length=255)

    created_at: datetime
    updated_at: datetime

class LocationCreate(BaseModel):
    name: str
    settlement_type: SettlementType
    region_id: Optional[uuid.UUID]

class LocationRead(BaseModel):
    id: uuid.UUID
    name: str
    settlement_type: SettlementType
    region_id: Optional[uuid.UUID]

    model_config = {"from_attributes": True}