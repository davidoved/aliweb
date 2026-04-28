from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func

from app.database import get_db
from app.models import Product, SellerQuality, Review
from app.schemas import SellerQualityResponse
from app.services.ai_service import AIService

router = APIRouter()


@router.get("/seller/{store_name}", response_model=SellerQualityResponse)
async def get_seller_quality(
    store_name: str,
    db: AsyncSession = Depends(get_db)
):
    """Get quality metrics for a specific seller"""
    result = await db.execute(
        select(SellerQuality).where(SellerQuality.store_name == store_name)
    )
    quality = result.scalar_one_or_none()
    
    if not quality:
        # Calculate on the fly
        quality = await _calculate_seller_quality(db, store_name)
    
    return quality


@router.get("/seller/{store_name}/detailed")
async def get_detailed_seller_analysis(
    store_name: str,
    db: AsyncSession = Depends(get_db)
):
    """Get detailed seller analysis including review authenticity"""
    # Get all products from this seller
    products_result = await db.execute(
        select(Product).where(Product.store_name == store_name)
    )
    products = products_result.scalars().all()
    
    if not products:
        raise HTTPException(status_code=404, detail="Seller not found")
    
    # Aggregate data
    total_reviews = 0
    avg_rating = 0
    product_ids = [p.id for p in products]
    
    # Get reviews for all products
    reviews_result = await db.execute(
        select(Review).where(Review.product_id.in_(product_ids))
    )
    reviews = reviews_result.scalars().all()
    
    total_reviews = len(reviews)
    if total_reviews > 0:
        avg_rating = sum(r.rating for r in reviews) / total_reviews
    
    # Check review authenticity
    reviews_data = [{"content": r.content, "rating": r.rating} for r in reviews]
    authenticity = await AIService.detect_bot_reviews(reviews_data)
    
    # Get seller quality record
    quality_result = await db.execute(
        select(SellerQuality).where(SellerQuality.store_name == store_name)
    )
    quality = quality_result.scalar_one_or_none()
    
    if quality:
        overall_score = quality.overall_score
        risk_level = quality.risk_level
    else:
        # Calculate risk level
        overall_score = _calculate_overall_score(avg_rating, total_reviews, authenticity)
        risk_level = _determine_risk_level(overall_score, authenticity)
    
    return {
        "store_name": store_name,
        "total_products": len(products),
        "total_reviews": total_reviews,
        "average_rating": round(avg_rating, 2),
        "review_authenticity_score": round(authenticity, 1),
        "overall_score": round(overall_score, 1),
        "risk_level": risk_level,
        "assessment": _get_risk_assessment(risk_level),
        "recommendations": _get_seller_recommendations(risk_level, authenticity)
    }


@router.get("/products/{product_id}/score")
async def get_product_quality_score(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get comprehensive quality score for a product"""
    result = await db.execute(
        select(Product).where(Product.id == product_id)
    )
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Get seller quality
    seller_quality = await _calculate_seller_quality(db, product.store_name)
    
    # Get reviews
    reviews_result = await db.execute(
        select(Review).where(Review.product_id == product_id)
    )
    reviews = reviews_result.scalars().all()
    
    # Calculate review authenticity
    reviews_data = [{"content": r.content, "rating": r.rating} for r in reviews]
    authenticity = await AIService.detect_bot_reviews(reviews_data)
    
    # Calculate product score
    rating_score = (product.rating or 3) / 5 * 30  # 30% weight
    seller_score = (seller_quality.overall_score or 50) / 100 * 30  # 30% weight
    review_score = min(100, len(reviews) * 2) / 100 * 20  # 20% weight (more reviews = better)
    authentic_score = authenticity / 100 * 20  # 20% weight
    
    total_score = rating_score + seller_score + review_score + authentic_score
    
    return {
        "product_id": product_id,
        "title": product.title,
        "overall_score": round(total_score, 1),
        "breakdown": {
            "rating_score": round(rating_score, 1),
            "seller_score": round(seller_score, 1),
            "review_volume_score": round(review_score, 1),
            "authenticity_score": round(authentic_score, 1)
        },
        "seller": {
            "name": product.store_name,
            "seller_score": seller_quality.overall_score,
            "risk_level": seller_quality.risk_level
        },
        "recommendation": _get_product_recommendation(total_score, authenticity)
    }


async def _calculate_seller_quality(db: AsyncSession, store_name: str) -> SellerQuality:
    """Calculate seller quality metrics"""
    # Get products by this seller
    result = await db.execute(
        select(Product).where(Product.store_name == store_name)
    )
    products = result.scalars().all()
    
    if not products:
        return SellerQuality(
            store_name=store_name,
            overall_score=50,
            risk_level="unknown"
        )
    
    # Calculate metrics
    avg_rating = sum(p.rating or 3 for p in products) / len(products)
    total_reviews = sum(p.review_count for p in products)
    
    # Simple scoring algorithm
    rating_score = (avg_rating / 5) * 40  # Rating is 40%
    review_score = min(40, total_reviews / 10)  # Review count up to 40%
    
    overall_score = rating_score + review_score
    
    # Determine risk level
    if overall_score >= 80:
        risk_level = "low"
    elif overall_score >= 60:
        risk_level = "medium"
    else:
        risk_level = "high"
    
    quality = SellerQuality(
        store_name=store_name,
        overall_score=round(overall_score, 1),
        store_age_months=0,  # Would need external data
        positive_feedback_rate=avg_rating / 5 * 100,
        shipping_speed_score=70,  # Default
        risk_level=risk_level,
        review_authenticity_score=70  # Default
    )
    
    db.add(quality)
    await db.commit()
    
    return quality


def _calculate_overall_score(avg_rating: float, review_count: int, authenticity: float) -> float:
    """Calculate overall seller score"""
    rating_score = (avg_rating / 5) * 40
    volume_score = min(30, review_count / 5)
    authentic_score = (authenticity / 100) * 30
    return rating_score + volume_score + authentic_score


def _determine_risk_level(score: float, authenticity: float) -> str:
    """Determine risk level based on scores"""
    if score >= 80 and authenticity >= 70:
        return "low"
    elif score >= 60 and authenticity >= 50:
        return "medium"
    return "high"


def _get_risk_assessment(risk_level: str) -> str:
    """Get human-readable risk assessment in Hebrew"""
    assessments = {
        "low": "מוכר אמין - ניתן לרכוש בביטחון",
        "medium": "מוכר סביר - קרא ביקורות לפני הרכישה",
        "high": "מוכר בעייתי - שקול אלטרנטיבות",
        "unknown": "אין מספיק נתונים - בדוק זהירות"
    }
    return assessments.get(risk_level, "לא ידוע")


def _get_seller_recommendations(risk_level: str, authenticity: float) -> List[str]:
    """Get recommendations based on seller assessment"""
    recs = []
    
    if risk_level == "high":
        recs.append("קרא את כל הביקורות בקפידה לפני הרכישה")
        recs.append("שקול לרכוש ממוכר עם דירוג גבוה יותר")
    
    if authenticity < 60:
        recs.append("חלק מהביקורות נראות מזויפות - היזהר")
    
    if not recs:
        recs.append("מוכר נראה אמין")
    
    return recs


def _get_product_recommendation(score: float, authenticity: float) -> str:
    """Get purchase recommendation"""
    if score >= 80 and authenticity >= 70:
        return "מומלץ לרכוש - מוצר איכותי ממוכר אמין"
    elif score >= 60:
        return "שקיל - קרא ביקורות לפני הרכישה"
    elif authenticity < 50:
        return "לא מומלץ - יש חשד לביקורות מזויפות"
    else:
        return "לא מומלץ - מוצר או מוכר בעייתי"
