from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.services.value_analyzer import ValueAnalyzer

router = APIRouter()


@router.get("/{product_id}/price-history")
async def get_price_analysis(
    product_id: int,
    days: int = 90,
    db: AsyncSession = Depends(get_db)
):
    """
    Get comprehensive price history analysis for a product
    
    - **product_id**: Product ID
    - **days**: Number of days to analyze (default: 90)
    
    Returns:
    - Current price vs historical prices
    - Deal score (0-100)
    - Price trend analysis
    - Recommendation whether to buy now or wait
    """
    from sqlalchemy import select
    from app.models import Product
    
    # Verify product exists
    result = await db.execute(
        select(Product).where(Product.id == product_id)
    )
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Analyze price history
    price_analysis = await ValueAnalyzer.analyze_price_history(
        db, product_id, days
    )
    
    return {
        "product_id": product_id,
        "product_name": product.title,
        "current_price": price_analysis.current_price,
        "price_history": {
            "lowest_ever": price_analysis.lowest_price,
            "highest_ever": price_analysis.highest_price,
            "average_90_days": round(price_analysis.average_price, 2),
            "median_price": round(price_analysis.median_price, 2),
            "volatility": round(price_analysis.price_volatility, 1)
        },
        "deal_assessment": {
            "is_all_time_low": price_analysis.is_all_time_low,
            "is_good_deal": price_analysis.is_good_deal,
            "deal_score": round(price_analysis.deal_score, 1),
            "deal_rating": (
                "🔥 Amazing" if price_analysis.deal_score >= 90 else
                "💰 Great" if price_analysis.deal_score >= 80 else
                "👍 Good" if price_analysis.deal_score >= 70 else
                "😐 Fair" if price_analysis.deal_score >= 60 else
                "⏰ Wait"
            ),
            "days_since_lowest": price_analysis.days_since_lowest,
            "price_trend": price_analysis.price_trend
        },
        "recommendation": price_analysis.recommendation,
        "prediction": {
            "predicted_next_price": round(price_analysis.predicted_next_price, 2) if price_analysis.predicted_next_price else None,
            "confidence": "medium" if price_analysis.predicted_next_price else "low"
        }
    }


@router.get("/{product_id}/review-quality")
async def get_review_analysis(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Analyze review quality and detect suspicious patterns
    
    Uses AI to detect:
    - Fake/bot reviews
    - Duplicate content
    - Extreme rating bias
    - Review authenticity
    
    Returns authenticity score and red flags
    """
    from sqlalchemy import select
    from app.models import Product
    
    # Verify product exists
    result = await db.execute(
        select(Product).where(Product.id == product_id)
    )
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Analyze review quality
    review_quality = await ValueAnalyzer.analyze_review_quality(
        db, product_id
    )
    
    return {
        "product_id": product_id,
        "product_name": product.title,
        "review_authenticity": {
            "authenticity_score": round(review_quality.authenticity_score, 1),
            "trust_level": (
                "🌟 Excellent" if review_quality.authenticity_score >= 90 else
                "✅ Good" if review_quality.authenticity_score >= 75 else
                "⚠️ Fair" if review_quality.authenticity_score >= 60 else
                "❌ Suspicious"
            ),
            "total_reviews": review_quality.total_reviews,
            "verified_reviews": review_quality.verified_reviews,
            "verified_percentage": round(
                review_quality.verified_reviews / review_quality.total_reviews * 100, 1
            ) if review_quality.total_reviews > 0 else 0,
            "suspicious_reviews": review_quality.suspicious_reviews
        },
        "review_quality": {
            "balance": review_quality.review_balance,
            "sentiment_breakdown": review_quality.sentiment_breakdown,
            "quality_indicators": review_quality.quality_indicators,
            "red_flags": review_quality.red_flags if review_quality.red_flags else []
        },
        "summary": {
            "can_trust_reviews": review_quality.authenticity_score >= 70,
            "main_concern": review_quality.red_flags[0] if review_quality.red_flags else None,
            "recommendation": (
                "Reviews appear genuine and trustworthy" 
                if review_quality.authenticity_score >= 80 
                else "Proceed with caution - some suspicious patterns detected"
            )
        }
    }


@router.get("/{product_id}/full-analysis")
async def get_full_value_analysis(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Get complete value analysis combining price, quality, and trust
    
    This is the main endpoint for value assessment - combines:
    - Price history analysis
    - Review quality check
    - Deal urgency assessment
    - Overall value score
    
    Use this to determine if a product is worth buying
    """
    from sqlalchemy import select
    from app.models import Product
    
    # Verify product exists
    result = await db.execute(
        select(Product).where(Product.id == product_id)
    )
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Get price analysis
    price_analysis = await ValueAnalyzer.analyze_price_history(db, product_id)
    
    # Get review analysis
    review_quality = await ValueAnalyzer.analyze_review_quality(db, product_id)
    
    # Calculate overall value
    value_score = await ValueAnalyzer.calculate_overall_value(db, product_id)
    
    # Generate full report
    report = ValueAnalyzer.generate_value_report(
        price_analysis, review_quality, value_score
    )
    
    return {
        "product_id": product_id,
        "product_name": product.title,
        "value_assessment": {
            "overall_score": round(value_score.overall_score, 1),
            "price_score": round(value_score.price_score, 1),
            "quality_score": round(value_score.quality_score, 1),
            "trust_score": round(value_score.trust_score, 1),
            "confidence": round(value_score.confidence * 100, 1)
        },
        "deal_urgency": {
            "level": value_score.deal_urgency,
            "recommendation": value_score.recommendation,
            "action_needed": value_score.deal_urgency in ['high', 'medium']
        },
        "details": report,
        "quick_summary": {
            "should_buy": value_score.overall_score >= 70,
            "reason": value_score.recommendation,
            "best_for": (
                "Quality seekers" if value_score.quality_score >= 80 
                else "Budget buyers" if value_score.price_score >= 80
                else "Balanced choice"
            )
        }
    }


@router.get("/compare")
async def compare_products_value(
    product_ids: str,  # comma-separated list
    db: AsyncSession = Depends(get_db)
):
    """
    Compare value scores across multiple products
    
    **product_ids**: Comma-separated list of product IDs (e.g., "1,2,3")
    
    Returns comparison of value scores to help choose the best option
    """
    try:
        ids = [int(x.strip()) for x in product_ids.split(",")]
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid product IDs format")
    
    if len(ids) < 2:
        raise HTTPException(status_code=400, detail="Please provide at least 2 product IDs")
    
    if len(ids) > 5:
        raise HTTPException(status_code=400, detail="Maximum 5 products can be compared")
    
    from sqlalchemy import select
    from app.models import Product
    
    comparisons = []
    
    for pid in ids:
        # Get product
        result = await db.execute(
            select(Product).where(Product.id == pid)
        )
        product = result.scalar_one_or_none()
        
        if not product:
            continue
        
        # Calculate value
        value_score = await ValueAnalyzer.calculate_overall_value(db, pid)
        
        comparisons.append({
            "product_id": pid,
            "name": product.title[:50],
            "price": product.price,
            "overall_score": round(value_score.overall_score, 1),
            "deal_urgency": value_score.deal_urgency,
            "recommendation": value_score.recommendation
        })
    
    # Sort by overall score
    comparisons.sort(key=lambda x: x["overall_score"], reverse=True)
    
    return {
        "comparison": comparisons,
        "winner": comparisons[0] if comparisons else None,
        "best_deal": next(
            (c for c in comparisons if c["deal_urgency"] == "high"), 
            None
        ),
        "summary": f"Best value: {comparisons[0]['name']}" if comparisons else "No valid products"
    }


@router.get("/deals/today")
async def get_todays_best_deals(
    min_deal_score: float = 70.0,
    category: Optional[str] = None,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    """
    Get today's best deals based on value analysis
    
    Automatically finds products with:
    - High deal scores
    - Good review quality
    - Low price compared to history
    
    **min_deal_score**: Minimum deal score (0-100)
    **category**: Filter by category (optional)
    **limit**: Number of results (default: 20)
    """
    from sqlalchemy import select
    from app.models import Product, PriceHistory
    
    # Get products with recent price history
    result = await db.execute(
        select(Product, PriceHistory)
        .join(PriceHistory, Product.id == PriceHistory.product_id)
        .where(PriceHistory.is_all_time_low == True)
        .order_by(Product.rating.desc())
        .limit(limit * 2)
    )
    
    products_data = result.all()
    
    deals = []
    
    for product, price_history in products_data:
        # Quick value calculation
        price_analysis = await ValueAnalyzer.analyze_price_history(
            db, product.id, days=30
        )
        
        if price_analysis.deal_score >= min_deal_score:
            deals.append({
                "product_id": product.id,
                "name": product.title,
                "category": product.category,
                "current_price": product.price,
                "original_price": product.original_price,
                "discount_pct": round(
                    (product.original_price - product.price) / product.original_price * 100
                ) if product.original_price else 0,
                "deal_score": round(price_analysis.deal_score, 1),
                "rating": product.rating,
                "store": product.store_name,
                "is_all_time_low": price_analysis.is_all_time_low,
                "affiliate_link": product.specs.get("affiliate_link") if product.specs else None
            })
    
    # Sort by deal score
    deals.sort(key=lambda x: x["deal_score"], reverse=True)
    
    return {
        "total_deals": len(deals),
        "deals": deals[:limit],
        "filters_applied": {
            "min_deal_score": min_deal_score,
            "category": category
        }
    }
