from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import get_db
from app.models import Product, Review, AIReviewSummary
from app.schemas import ReviewCreate, ReviewResponse, AIReviewSummaryResponse
from app.services.ai_service import AIService

router = APIRouter()


@router.get("/{product_id}/summary", response_model=AIReviewSummaryResponse)
async def get_review_summary(
    product_id: int,
    force_refresh: bool = False,
    db: AsyncSession = Depends(get_db)
):
    """
    Get AI-powered review summary: 3 reasons to buy, 3 reasons to skip
    """
    # Check for existing summary
    if not force_refresh:
        result = await db.execute(
            select(AIReviewSummary).where(AIReviewSummary.product_id == product_id)
        )
        existing = result.scalar_one_or_none()
        if existing:
            return existing
    
    # Get product reviews
    result = await db.execute(
        select(Review).where(Review.product_id == product_id)
    )
    reviews = result.scalars().all()
    
    if not reviews:
        raise HTTPException(status_code=404, detail="No reviews found for this product")
    
    # Convert to dict for AI service
    reviews_data = [
        {
            "rating": r.rating,
            "content": r.content,
            "verified": r.verified_purchase
        }
        for r in reviews
    ]
    
    # Generate AI summary
    summary = await AIService.analyze_reviews(product_id, reviews_data)
    
    # Save summary
    db_summary = AIReviewSummary(
        product_id=product_id,
        pros=summary.pros,
        cons=summary.cons,
        sentiment_score=summary.sentiment_score,
        key_themes=summary.key_themes,
        summary_text=summary.summary_text
    )
    db.add(db_summary)
    await db.commit()
    await db.refresh(db_summary)
    
    return db_summary


@router.get("/{product_id}", response_model=List[ReviewResponse])
async def get_product_reviews(
    product_id: int,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Get reviews for a product"""
    result = await db.execute(
        select(Review)
        .where(Review.product_id == product_id)
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()


@router.post("/{product_id}", response_model=ReviewResponse)
async def add_review(
    product_id: int,
    review: ReviewCreate,
    db: AsyncSession = Depends(get_db)
):
    """Add a review to a product"""
    # Check product exists
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db_review = Review(
        product_id=product_id,
        **review.model_dump()
    )
    db.add(db_review)
    
    # Update product review count
    product.review_count += 1
    
    await db.commit()
    await db.refresh(db_review)
    return db_review


@router.get("/{product_id}/authenticity")
async def check_review_authenticity(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Check reviews for bot/authenticity patterns"""
    result = await db.execute(
        select(Review).where(Review.product_id == product_id)
    )
    reviews = result.scalars().all()
    
    reviews_data = [
        {
            "content": r.content,
            "rating": r.rating,
            "created_at": r.created_at
        }
        for r in reviews
    ]
    
    authenticity_score = await AIService.detect_bot_reviews(reviews_data)
    
    return {
        "product_id": product_id,
        "total_reviews": len(reviews),
        "authenticity_score": authenticity_score,
        "assessment": "הביקורות נראות אמיתיות" if authenticity_score > 70 else "חלק מהביקורות עשויות להיות מזויפות"
    }
