from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Product, PriceHistory, PriceAlert
from app.schemas import (
    PriceHistoryResponse, 
    PriceAlertCreate, 
    PriceAlertResponse
)
from app.services.price_service import PriceService

router = APIRouter()


@router.get("/{product_id}/history", response_model=List[PriceHistoryResponse])
async def get_price_history(
    product_id: int,
    days: int = 90,
    db: AsyncSession = Depends(get_db)
):
    """Get price history for a product"""
    history = await PriceService.get_price_history(db, product_id, days)
    return history


@router.get("/{product_id}/statistics")
async def get_price_statistics(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get price statistics including all-time low/high"""
    from sqlalchemy import select
    
    # Verify product exists
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    stats = await PriceService.get_price_statistics(db, product_id)
    return {
        "product_id": product_id,
        "current_price": stats["current_price"],
        "all_time_low": stats["all_time_low"],
        "all_time_high": stats["all_time_high"],
        "average_price": stats["average_price"],
        "price_drops_count": stats["price_drops_count"],
        "records_count": stats["records_count"],
        "is_currently_lowest": stats["current_price"] == stats["all_time_low"] if stats["current_price"] else False
    }


@router.get("/deals/all-time-low")
async def get_all_time_low_deals(
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    """Get products currently at their all-time lowest price"""
    deals = await PriceService.get_all_time_low_products(db, limit)
    
    return [
        {
            "product_id": d["product"].id,
            "title": d["product"].title,
            "current_price": d["current_price"],
            "category": d["product"].category,
            "store": d["product"].store_name,
            "detected_at": d["recorded_at"]
        }
        for d in deals
    ]


@router.post("/alerts", response_model=PriceAlertResponse)
async def create_price_alert(
    alert: PriceAlertCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a price drop alert"""
    from sqlalchemy import select
    
    # Verify product exists
    result = await db.execute(select(Product).where(Product.id == alert.product_id))
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db_alert = await PriceService.create_price_alert(db, alert)
    return db_alert


@router.get("/alerts/{email}", response_model=List[PriceAlertResponse])
async def get_user_alerts(
    email: str,
    db: AsyncSession = Depends(get_db)
):
    """Get all price alerts for a user"""
    from sqlalchemy import select
    
    result = await db.execute(
        select(PriceAlert).where(PriceAlert.email == email)
    )
    return result.scalars().all()


@router.post("/{product_id}/record")
async def record_current_price(
    product_id: int,
    price: float,
    currency: str = "USD",
    db: AsyncSession = Depends(get_db)
):
    """Record current price (used by scraper/scheduler)"""
    from sqlalchemy import select
    
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    price_record = await PriceService.record_price(db, product_id, price, currency)
    
    # Check and trigger alerts
    triggered = await PriceService.check_and_trigger_alerts(db, product_id, price)
    
    return {
        "recorded": True,
        "is_all_time_low": price_record.is_all_time_low,
        "alerts_triggered": len(triggered),
        "triggered_emails": [t["email"] for t in triggered]
    }
