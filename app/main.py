from fastapi import FastAPI

from app.api import items, listings, marketplaces, products, suppliers

app = FastAPI(title="Dropshipping ERP", version="0.1.0")

app.include_router(suppliers.router, prefix="/api/v1")
app.include_router(items.router, prefix="/api/v1")
app.include_router(products.router, prefix="/api/v1")
app.include_router(marketplaces.router, prefix="/api/v1")
app.include_router(listings.router, prefix="/api/v1")


@app.get("/health")
async def health():
    return {"status": "ok"}
