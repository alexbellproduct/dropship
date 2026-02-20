from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.marketplace import Marketplace
from app.schemas.marketplace import MarketplaceCreate, MarketplaceResponse, MarketplaceUpdate

router = APIRouter(prefix="/marketplaces", tags=["marketplaces"])


@router.get("", response_model=list[MarketplaceResponse])
async def list_marketplaces(
    offset: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(Marketplace).offset(offset).limit(limit))
    return result.scalars().all()


@router.post("", response_model=MarketplaceResponse, status_code=201)
async def create_marketplace(data: MarketplaceCreate, db: AsyncSession = Depends(get_db)):
    marketplace = Marketplace(**data.model_dump())
    db.add(marketplace)
    await db.commit()
    await db.refresh(marketplace)
    return marketplace


@router.get("/{marketplace_id}", response_model=MarketplaceResponse)
async def get_marketplace(marketplace_id: UUID, db: AsyncSession = Depends(get_db)):
    marketplace = await db.get(Marketplace, marketplace_id)
    if not marketplace:
        raise HTTPException(404, "Marketplace not found")
    return marketplace


@router.patch("/{marketplace_id}", response_model=MarketplaceResponse)
async def update_marketplace(marketplace_id: UUID, data: MarketplaceUpdate, db: AsyncSession = Depends(get_db)):
    marketplace = await db.get(Marketplace, marketplace_id)
    if not marketplace:
        raise HTTPException(404, "Marketplace not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(marketplace, key, value)
    await db.commit()
    await db.refresh(marketplace)
    return marketplace


@router.delete("/{marketplace_id}", status_code=204)
async def delete_marketplace(marketplace_id: UUID, db: AsyncSession = Depends(get_db)):
    marketplace = await db.get(Marketplace, marketplace_id)
    if not marketplace:
        raise HTTPException(404, "Marketplace not found")
    await db.delete(marketplace)
    await db.commit()
