from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.schemas.item import ItemResponse
from app.schemas.listing import ListingResponse


class ProductItemCreate(BaseModel):
    item_id: UUID
    quantity: int = 1
    is_primary: bool = False


class ProductItemResponse(BaseModel):
    id: UUID
    product_id: UUID
    item_id: UUID
    quantity: int
    is_primary: bool
    item: ItemResponse | None = None

    model_config = {"from_attributes": True}


class ProductCreate(BaseModel):
    name: str
    description: str | None = None
    photos: list[str] | None = None
    videos: list[str] | None = None
    is_bundle: bool = False
    notes: str | None = None


class ProductUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    photos: list[str] | None = None
    videos: list[str] | None = None
    is_bundle: bool | None = None
    notes: str | None = None


class ProductResponse(BaseModel):
    id: UUID
    name: str
    description: str | None
    photos: list[str] | None
    videos: list[str] | None
    is_bundle: bool
    notes: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class ProductDetailResponse(ProductResponse):
    product_items: list[ProductItemResponse] = []
    listings: list[ListingResponse] = []
