from datetime import datetime
from decimal import Decimal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, HttpUrl

class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=300)
    sku: str | None = None
    gtin: str | None = None
    currency: str = Field(default="EUR", min_length=3, max_length=3)

class ProductOut(BaseModel):
    id: UUID
    name: str
    sku: str | None
    gtin: str | None
    currency: str
    model_config = ConfigDict(from_attributes=True)

class CompetitorCreate(BaseModel):
    name: str
    domain: str

class MatchCreate(BaseModel):
    product_id: UUID
    competitor_id: UUID
    source_url: HttpUrl
    verified: bool = False

class ObservationCreate(BaseModel):
    product_match_id: UUID
    price: Decimal = Field(gt=0)
    currency: str = Field(min_length=3, max_length=3)
    availability: str | None = None
    collected_at: datetime
    source_url: HttpUrl
