from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class ItemCreate(BaseModel):
    supplier_id: UUID
    sku: str
    name: str
    description: str | None = None
    price: Decimal
    currency: str = "RUB"
    url: str | None = None
    in_stock: bool = True
    notes: str | None = None


class ItemUpdate(BaseModel):
    sku: str | None = None
    name: str | None = None
    description: str | None = None
    price: Decimal | None = None
    currency: str | None = None
    url: str | None = None
    in_stock: bool | None = None
    notes: str | None = None


class ItemResponse(BaseModel):
    id: UUID
    supplier_id: UUID
    sku: str
    name: str
    description: str | None
    price: Decimal
    currency: str
    url: str | None
    in_stock: bool
    notes: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
