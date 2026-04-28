from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Product
from app.schemas import ProductResponse, ProductSearchFilters, ProductCreate
from app.services.kosher_service import KosherService

router = APIRouter()


@router.get("/search", response_model=List[ProductResponse])
async def search_products(
    query: str = Query(None, description="Search query"),
    category: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    min_rating: Optional[float] = None,
    kosher_only: bool = False,
    kosher_category: Optional[str] = None,
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db)
):
    """Search products with filters including kosher categories"""
    from sqlalchemy import select, and_
    
    sql_query = select(Product)
    
    if query:
        sql_query = sql_query.where(
            Product.title.contains(query) | Product.description.contains(query)
        )
    
    if category:
        sql_query = sql_query.where(Product.category == category)
    
    if min_price is not None:
        sql_query = sql_query.where(Product.price >= min_price)
    if max_price is not None:
        sql_query = sql_query.where(Product.price <= max_price)
    
    if min_rating is not None:
        sql_query = sql_query.where(Product.rating >= min_rating)
    
    if kosher_only:
        sql_query = sql_query.where(Product.kosher_tags != [])
    
    if kosher_category:
        kosher_data = KosherService.KOSHER_CATEGORIES.get(kosher_category)
        if kosher_data:
            tags = kosher_data["tags"]
            for tag in tags:
                sql_query = sql_query.where(Product.kosher_tags.contains([tag]))
    
    sql_query = sql_query.offset(skip).limit(limit)
    
    result = await db.execute(sql_query)
    products = result.scalars().all()
    return products


@router.get("/kosher", response_model=List[ProductResponse])
async def get_kosher_products(
    category: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """Get products suitable for religious/Jewish audience"""
    products = await KosherService.get_kosher_products(db, category=category)
    return products


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    include_affiliate: bool = True,
    db: AsyncSession = Depends(get_db)
):
    """Get product details with affiliate link"""
    from sqlalchemy import select
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Extract affiliate info from specs
    if include_affiliate and product.specs:
        product.affiliate_link = product.specs.get("affiliate_link")
        product.commission_rate = product.specs.get("commission_rate", 0.05)
        product.discount_percentage = product.specs.get("discount", 0)
    
    return product


@router.post("/", response_model=ProductResponse)
async def create_product(
    product: ProductCreate,
    db: AsyncSession = Depends(get_db)
):
    """Add a new product"""
    # Auto-detect kosher tags
    kosher_tags = KosherService.tag_product_kosher(product)
    
    db_product = Product(
        **product.model_dump(),
        kosher_tags=kosher_tags
    )
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return db_product


@router.get("/kosher/categories")
async def get_kosher_categories():
    """Get all kosher product categories"""
    return [
        {
            "id": key,
            "name": data["name"],
            "description": data["description"],
            "requirements": data["requirements"]
        }
        for key, data in KosherService.KOSHER_CATEGORIES.items()
    ]


@router.get("/{product_id}/affiliate")
async def get_affiliate_link(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get affiliate link and commission details for a product"""
    from sqlalchemy import select
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    affiliate_link = product.specs.get("affiliate_link") if product.specs else None
    commission_rate = product.specs.get("commission_rate", 0.05) if product.specs else 0.05
    discount = product.specs.get("discount", 0) if product.specs else 0
    
    estimated_commission = product.price * commission_rate
    
    return {
        "product_id": product_id,
        "title": product.title,
        "affiliate_link": affiliate_link or product.product_url,
        "commission_rate": commission_rate,
        "estimated_commission_usd": round(estimated_commission, 2),
        "tracking_id": "ali_smart_finder_v1",
        "price": product.price,
        "original_price": product.original_price,
        "discount_percentage": discount,
        "potential_savings": round(product.original_price - product.price, 2) if product.original_price else 0
    }


from fastapi import HTTPException
