from datetime import datetime, timedelta
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func
from app.models import Product, PriceHistory, PriceAlert
from app.schemas import PriceHistoryResponse, PriceAlertCreate, PriceAlertResponse


class PriceService:
    """Service for price tracking and alerts"""
    
    @staticmethod
    async def record_price(db: AsyncSession, product_id: int, price: float, currency: str = "USD") -> PriceHistory:
        """Record a new price point for a product"""
        # Check if this is an all-time low
        result = await db.execute(
            select(func.min(PriceHistory.price)).where(PriceHistory.product_id == product_id)
        )
        min_historical_price = result.scalar()
        
        is_all_time_low = False
        if min_historical_price is None or price < min_historical_price:
            is_all_time_low = True
        
        price_record = PriceHistory(
            product_id=product_id,
            price=price,
            currency=currency,
            is_all_time_low=is_all_time_low
        )
        db.add(price_record)
        await db.commit()
        await db.refresh(price_record)
        
        return price_record
    
    @staticmethod
    async def get_price_history(
        db: AsyncSession, 
        product_id: int, 
        days: int = 90
    ) -> List[PriceHistoryResponse]:
        """Get price history for a product"""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        
        result = await db.execute(
            select(PriceHistory)
            .where(and_(
                PriceHistory.product_id == product_id,
                PriceHistory.recorded_at >= cutoff_date
            ))
            .order_by(PriceHistory.recorded_at)
        )
        
        return result.scalars().all()
    
    @staticmethod
    async def get_price_statistics(db: AsyncSession, product_id: int) -> dict:
        """Get price statistics for a product"""
        result = await db.execute(
            select(
                func.min(PriceHistory.price).label("min_price"),
                func.max(PriceHistory.price).label("max_price"),
                func.avg(PriceHistory.price).label("avg_price"),
                func.count(PriceHistory.id).label("records_count")
            )
            .where(PriceHistory.product_id == product_id)
        )
        
        stats = result.one()
        
        # Get current price
        current = await db.execute(
            select(PriceHistory)
            .where(PriceHistory.product_id == product_id)
            .order_by(PriceHistory.recorded_at.desc())
            .limit(1)
        )
        current_price = current.scalar_one_or_none()
        
        return {
            "current_price": current_price.price if current_price else None,
            "all_time_low": stats.min_price,
            "all_time_high": stats.max_price,
            "average_price": round(stats.avg_price, 2) if stats.avg_price else None,
            "price_drops_count": await PriceService._count_price_drops(db, product_id),
            "records_count": stats.records_count or 0
        }
    
    @staticmethod
    async def _count_price_drops(db: AsyncSession, product_id: int) -> int:
        """Count significant price drops (>10%)"""
        result = await db.execute(
            select(PriceHistory)
            .where(PriceHistory.product_id == product_id)
            .order_by(PriceHistory.recorded_at)
        )
        history = result.scalars().all()
        
        if len(history) < 2:
            return 0
        
        drops = 0
        for i in range(1, len(history)):
            prev_price = history[i-1].price
            curr_price = history[i].price
            if prev_price > 0 and (prev_price - curr_price) / prev_price > 0.10:
                drops += 1
        
        return drops
    
    @staticmethod
    async def create_price_alert(
        db: AsyncSession, 
        alert: PriceAlertCreate
    ) -> PriceAlertResponse:
        """Create a new price alert"""
        db_alert = PriceAlert(
            product_id=alert.product_id,
            target_price=alert.target_price,
            email=alert.email,
            is_active=True
        )
        db.add(db_alert)
        await db.commit()
        await db.refresh(db_alert)
        return db_alert
    
    @staticmethod
    async def check_and_trigger_alerts(db: AsyncSession, product_id: int, current_price: float):
        """Check if any alerts should be triggered"""
        result = await db.execute(
            select(PriceAlert)
            .where(and_(
                PriceAlert.product_id == product_id,
                PriceAlert.is_active == True,
                PriceAlert.target_price >= current_price
            ))
        )
        alerts = result.scalars().all()
        
        triggered = []
        for alert in alerts:
            alert.is_active = False
            alert.triggered_at = datetime.utcnow()
            triggered.append({
                "email": alert.email,
                "target_price": alert.target_price,
                "actual_price": current_price
            })
        
        await db.commit()
        return triggered
    
    @staticmethod
    async def get_all_time_low_products(db: AsyncSession, limit: int = 20) -> List[dict]:
        """Get products currently at their all-time low price"""
        result = await db.execute(
            select(Product, PriceHistory)
            .join(PriceHistory, Product.id == PriceHistory.product_id)
            .where(PriceHistory.is_all_time_low == True)
            .order_by(PriceHistory.recorded_at.desc())
            .limit(limit)
        )
        
        products = []
        for product, price_record in result.all():
            products.append({
                "product": product,
                "current_price": price_record.price,
                "recorded_at": price_record.recorded_at
            })
        
        return products
