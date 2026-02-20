from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class MarketplaceCreate(BaseModel):
    name: str
    slug: str
    commission_pct: Decimal | None = None
    notes: str | None = None


class MarketplaceUpdate(BaseModel):
    name: str | None = None
    slug: str | None = None
    commission_pct: Decimal | None = None
    notes: str | None = None


class MarketplaceResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    commission_pct: Decimal | None
    notes: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
