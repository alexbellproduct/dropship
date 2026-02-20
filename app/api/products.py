from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_db
from app.models.product import Product, ProductItem
from app.schemas.product import (
    ProductCreate,
    ProductDetailResponse,
    ProductItemCreate,
    ProductItemResponse,
    ProductResponse,
    ProductUpdate,
)

router = APIRouter(prefix="/products", tags=["products"])


@router.get("", response_model=list[ProductResponse])
async def list_products(
    offset: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(Product).offset(offset).limit(limit))
    return result.scalars().all()


@router.post("", response_model=ProductResponse, status_code=201)
async def create_product(data: ProductCreate, db: AsyncSession = Depends(get_db)):
    product = Product(**data.model_dump())
    db.add(product)
    await db.commit()
    await db.refresh(product)
    return product


@router.get("/{product_id}", response_model=ProductDetailResponse)
async def get_product(product_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Product)
        .where(Product.id == product_id)
        .options(
            selectinload(Product.product_items).selectinload(ProductItem.item),
            selectinload(Product.listings),
        )
    )
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(404, "Product not found")
    return product


@router.patch("/{product_id}", response_model=ProductResponse)
async def update_product(product_id: UUID, data: ProductUpdate, db: AsyncSession = Depends(get_db)):
    product = await db.get(Product, product_id)
    if not product:
        raise HTTPException(404, "Product not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(product, key, value)
    await db.commit()
    await db.refresh(product)
    return product


@router.delete("/{product_id}", status_code=204)
async def delete_product(product_id: UUID, db: AsyncSession = Depends(get_db)):
    product = await db.get(Product, product_id)
    if not product:
        raise HTTPException(404, "Product not found")
    await db.delete(product)
    await db.commit()


@router.post("/{product_id}/items", response_model=ProductItemResponse, status_code=201)
async def add_product_item(product_id: UUID, data: ProductItemCreate, db: AsyncSession = Depends(get_db)):
    product = await db.get(Product, product_id)
    if not product:
        raise HTTPException(404, "Product not found")
    product_item = ProductItem(product_id=product_id, **data.model_dump())
    db.add(product_item)
    await db.commit()
    await db.refresh(product_item)
    return product_item


@router.delete("/{product_id}/items/{item_id}", status_code=204)
async def remove_product_item(product_id: UUID, item_id: UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(ProductItem).where(
            ProductItem.product_id == product_id,
            ProductItem.item_id == item_id,
        )
    )
    product_item = result.scalar_one_or_none()
    if not product_item:
        raise HTTPException(404, "ProductItem link not found")
    await db.delete(product_item)
    await db.commit()
