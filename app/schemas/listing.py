from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel

from app.models.listing import ListingStatus


class ListingCreate(BaseModel):
    product_id: UUID
    marketplace_id: UUID
    external_id: str | None = None
    external_url: str | None = None
    status: ListingStatus = ListingStatus.draft
    selling_price: Decimal | None = None
    cost_price: Decimal | None = None
    notes: str | None = None


class ListingUpdate(BaseModel):
    external_id: str | None = None
    external_url: str | None = None
    status: ListingStatus | None = None
    selling_price: Decimal | None = None
    cost_price: Decimal | None = None
    notes: str | None = None


class ListingResponse(BaseModel):
    id: UUID
    product_id: UUID
    marketplace_id: UUID
    external_id: str | None
    external_url: str | None
    status: ListingStatus
    selling_price: Decimal | None
    cost_price: Decimal | None
    notes: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
