from uuid import UUID
from fastapi import FastAPI, Depends, Header, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_session, engine
from app.models import Base, Product, Tenant, Competitor, ProductMatch, PriceObservation
from app.schemas import ProductCreate, ProductOut, CompetitorCreate, MatchCreate, ObservationCreate
from app.config import settings

app = FastAPI(title="PricePilot AI API", version="0.1.0")

async def current_tenant(x_tenant_id: str | None = Header(default=None)) -> UUID:
    # Development-only tenant selector. Replace with authenticated membership.
    if settings.app_env != "development":
        raise HTTPException(501, "Implement authenticated tenant resolution")
    return UUID(x_tenant_id or settings.demo_tenant_id)

@app.on_event("startup")
async def startup():
    # Local prototype only; use Alembic migrations in production.
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/products", response_model=ProductOut)
async def create_product(payload: ProductCreate, tenant_id: UUID = Depends(current_tenant),
                         db: AsyncSession = Depends(get_session)):
    tenant = await db.get(Tenant, tenant_id)
    if tenant is None:
        db.add(Tenant(id=tenant_id, name="Development tenant"))
        await db.flush()
    obj = Product(tenant_id=tenant_id, **payload.model_dump())
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return obj

@app.get("/products", response_model=list[ProductOut])
async def list_products(tenant_id: UUID = Depends(current_tenant),
                        db: AsyncSession = Depends(get_session)):
    rows = await db.scalars(select(Product).where(Product.tenant_id == tenant_id))
    return list(rows)

@app.post("/competitors")
async def create_competitor(payload: CompetitorCreate, tenant_id: UUID = Depends(current_tenant),
                            db: AsyncSession = Depends(get_session)):
    obj = Competitor(tenant_id=tenant_id, **payload.model_dump())
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return {"id": str(obj.id), "name": obj.name, "domain": obj.domain}

@app.post("/matches")
async def create_match(payload: MatchCreate, tenant_id: UUID = Depends(current_tenant),
                       db: AsyncSession = Depends(get_session)):
    product = await db.scalar(select(Product).where(Product.id == payload.product_id,
                                                      Product.tenant_id == tenant_id))
    competitor = await db.scalar(select(Competitor).where(Competitor.id == payload.competitor_id,
                                                            Competitor.tenant_id == tenant_id))
    if not product or not competitor:
        raise HTTPException(404, "Product or competitor not found for this tenant")
    obj = ProductMatch(tenant_id=tenant_id, **payload.model_dump(mode="json"))
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return {"id": str(obj.id), "verified": obj.verified}

@app.post("/observations")
async def create_observation(payload: ObservationCreate, tenant_id: UUID = Depends(current_tenant),
                             db: AsyncSession = Depends(get_session)):
    match = await db.scalar(select(ProductMatch).where(
        ProductMatch.id == payload.product_match_id, ProductMatch.tenant_id == tenant_id))
    if not match:
        raise HTTPException(404, "Product match not found")
    obj = PriceObservation(tenant_id=tenant_id, **payload.model_dump(mode="json"))
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return {"id": obj.id, "price": str(obj.price)}
