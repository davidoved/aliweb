"""
Value Analyzer - The Deal Hunter & Review Summarizer
AI-powered price history analysis and review quality assessment
"""
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime, timedelta
from statistics import mean, stdev
import math
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func
from app.models import Product, PriceHistory, Review


@dataclass
class PriceAnalysis:
    """Price analysis result"""
    current_price: float
    lowest_price: float
    highest_price: float
    average_price: float
    median_price: float
    price_volatility: float  # Standard deviation
    days_at_current_price: int
    days_since_lowest: int
    is_all_time_low: bool
    is_good_deal: bool
    deal_score: float  # 0-100
    recommendation: str
    price_trend: str  # 'rising', 'falling', 'stable'
    predicted_next_price: Optional[float]


@dataclass
class ReviewQuality:
    """Review quality analysis"""
    total_reviews: int
    verified_reviews: int
    suspicious_reviews: int
    authenticity_score: float  # 0-100
    helpful_reviews: int
    review_balance: str  # 'balanced', 'biased_positive', 'biased_negative'
    sentiment_breakdown: Dict[str, int]
    quality_indicators: List[str]
    red_flags: List[str]


@dataclass
class ValueScore:
    """Overall value score"""
    product_id: int
    overall_score: float  # 0-100
    price_score: float  # 0-100
    quality_score: float  # 0-100
    trust_score: float  # 0-100
    deal_urgency: str  # 'high', 'medium', 'low', 'none'
    recommendation: str
    confidence: float  # 0-1


class ValueAnalyzer:
    """
    Advanced value analysis engine
    """
    
    # Deal thresholds
    DEAL_THRESHOLDS = {
        'amazing': 0.90,  # 90% of lowest price
        'great': 0.80,    # 80% of lowest price
        'good': 0.70,     # 70% of lowest price
        'fair': 0.60      # 60% of lowest price
    }
    
    # Review patterns for bot detection
    SUSPICIOUS_PATTERNS = [
        'duplicate_content',
        'extreme_ratings_only',
        'similar_timestamps',
        'generic_content',
        'reviewer_name_pattern'
    ]
    
    @staticmethod
    async def analyze_price_history(
        db: AsyncSession,
        product_id: int,
        days_history: int = 90
    ) -> PriceAnalysis:
        """
        Analyze price history for a product
        """
        cutoff_date = datetime.utcnow() - timedelta(days=days_history)
        
        # Get price history
        result = await db.execute(
            select(PriceHistory)
            .where(
                and_(
                    PriceHistory.product_id == product_id,
                    PriceHistory.recorded_at >= cutoff_date
                )
            )
            .order_by(PriceHistory.recorded_at)
        )
        
        history = result.scalars().all()
        
        if not history:
            return ValueAnalyzer._create_empty_analysis()
        
        prices = [h.price for h in history]
        current_price = prices[-1]
        
        # Calculate statistics
        lowest_price = min(prices)
        highest_price = max(prices)
        average_price = mean(prices)
        median_price = sorted(prices)[len(prices) // 2]
        
        # Calculate volatility
        if len(prices) > 1:
            try:
                price_volatility = stdev(prices) / average_price * 100
            except:
                price_volatility = 0
        else:
            price_volatility = 0
        
        # Days calculations
        days_at_current = sum(1 for p in prices if p == current_price)
        
        # Find when lowest price occurred
        lowest_idx = prices.index(lowest_price)
        lowest_date = history[lowest_idx].recorded_at
        days_since_lowest = (datetime.utcnow() - lowest_date).days
        
        # Is it all time low?
        is_all_time_low = current_price == lowest_price
        
        # Determine trend
        if len(prices) >= 7:
            recent_avg = mean(prices[-7:])
            older_avg = mean(prices[:7]) if len(prices) >= 14 else mean(prices[:len(prices)//2])
            
            if recent_avg < older_avg * 0.95:
                trend = 'falling'
            elif recent_avg > older_avg * 1.05:
                trend = 'rising'
            else:
                trend = 'stable'
        else:
            trend = 'stable'
        
        # Calculate deal score
        deal_score = ValueAnalyzer._calculate_deal_score(
            current_price, lowest_price, highest_price, average_price, price_volatility
        )
        
        # Is it a good deal?
        is_good_deal = deal_score >= 70
        
        # Generate recommendation
        recommendation = ValueAnalyzer._generate_price_recommendation(
            current_price, lowest_price, is_all_time_low, trend, days_since_lowest
        )
        
        # Predict next price (simple linear trend)
        predicted_next = None
        if len(prices) >= 5:
            recent_trend = (prices[-1] - prices[-5]) / 5
            predicted_next = current_price + recent_trend
        
        return PriceAnalysis(
            current_price=current_price,
            lowest_price=lowest_price,
            highest_price=highest_price,
            average_price=average_price,
            median_price=median_price,
            price_volatility=price_volatility,
            days_at_current_price=days_at_current,
            days_since_lowest=days_since_lowest,
            is_all_time_low=is_all_time_low,
            is_good_deal=is_good_deal,
            deal_score=deal_score,
            recommendation=recommendation,
            price_trend=trend,
            predicted_next_price=predicted_next
        )
    
    @staticmethod
    def _calculate_deal_score(
        current: float,
        lowest: float,
        highest: float,
        average: float,
        volatility: float
    ) -> float:
        """Calculate deal score 0-100"""
        
        score = 0.0
        
        # Proximity to lowest price (50%)
        if highest > lowest:
            price_ratio = (highest - current) / (highest - lowest)
            score += price_ratio * 50
        
        # Below average bonus (20%)
        if current < average:
            below_avg_pct = (average - current) / average
            score += min(below_avg_pct * 100, 20)
        
        # Low volatility bonus (20%)
        if volatility < 10:
            score += 20
        elif volatility < 20:
            score += 10
        
        # Is all time low (10%)
        if current == lowest:
            score += 10
        
        return min(100, score)
    
    @staticmethod
    def _generate_price_recommendation(
        current: float,
        lowest: float,
        is_all_time_low: bool,
        trend: str,
        days_since_lowest: int
    ) -> str:
        """Generate price recommendation"""
        
        if is_all_time_low:
            return "🔥 מחיר היסטורי! זה הזמן הטוב ביותר לקנות"
        
        if current <= lowest * 1.05:
            return "💰 מחיר מעולה! קרוב מאוד למחיר הנמוך ביותר"
        
        if trend == 'falling' and days_since_lowest < 7:
            return "📉 המחיר יורד לאחרונה. אולי כדאי לחכות עוד קצת?"
        
        if trend == 'rising':
            return "📈 המחיר עולה! אם אתה צריך את זה, עדיף לקנות עכשיו"
        
        if current > lowest * 1.3:
            return "⏰ המחיר גבוה מהרגיל. שקול להמתין למבצע"
        
        return "✓ מחיר הוגן. לא הכי טוב אבל גם לא רע"
    
    @staticmethod
    async def analyze_review_quality(
        db: AsyncSession,
        product_id: int
    ) -> ReviewQuality:
        """
        Analyze review quality and detect suspicious patterns
        """
        result = await db.execute(
            select(Review).where(Review.product_id == product_id)
        )
        
        reviews = result.scalars().all()
        
        if not reviews:
            return ReviewQuality(
                total_reviews=0,
                verified_reviews=0,
                suspicious_reviews=0,
                authenticity_score=0,
                helpful_reviews=0,
                review_balance='unknown',
                sentiment_breakdown={},
                quality_indicators=[],
                red_flags=["No reviews available"]
            )
        
        total = len(reviews)
        verified = sum(1 for r in reviews if r.verified_purchase)
        
        # Analyze ratings
        ratings = [r.rating for r in reviews]
        rating_counts = {5: 0, 4: 0, 3: 0, 2: 0, 1: 0}
        for r in ratings:
            rating_counts[r] = rating_counts.get(r, 0) + 1
        
        # Check for suspicious patterns
        suspicious = 0
        red_flags = []
        
        # Check for duplicate content
        contents = [r.content for r in reviews]
        unique_contents = set(contents)
        if len(unique_contents) < len(contents) * 0.9:
            suspicious += len(contents) - len(unique_contents)
            red_flags.append("⚠️ נמצאו ביקורות כפולות או דומות מדי")
        
        # Check for extreme rating bias
        extreme_ratings = rating_counts[5] + rating_counts[1]
        if extreme_ratings > total * 0.8:
            red_flags.append("⚠️ רוב הביקורות הן דירוגים קיצוניים (1 או 5 כוכבים)")
            suspicious += total * 0.1
        
        # Check for only 5-star reviews
        if rating_counts[5] > total * 0.9:
            red_flags.append("⚠️ יותר מדי ביקורות חיוביות בלבד - ייתכן שמסולקות ביקורות שליליות")
        
        # Calculate authenticity score
        authenticity = 100
        
        # Verified purchase bonus
        if verified / total > 0.7:
            authenticity += 10
        
        # Penalties
        authenticity -= (suspicious / total) * 50
        authenticity -= len(red_flags) * 10
        authenticity = max(0, min(100, authenticity))
        
        # Review balance
        positive = rating_counts[5] + rating_counts[4]
        negative = rating_counts[2] + rating_counts[1]
        
        if positive / total > 0.9:
            balance = 'biased_positive'
        elif negative / total > 0.4:
            balance = 'biased_negative'
        else:
            balance = 'balanced'
        
        # Sentiment breakdown
        sentiment = {
            'excellent': rating_counts[5],
            'good': rating_counts[4],
            'average': rating_counts[3],
            'poor': rating_counts[2],
            'terrible': rating_counts[1]
        }
        
        # Quality indicators
        indicators = []
        if verified / total > 0.8:
            indicators.append("✓ רוב הביקורות מאימות קנייה")
        if rating_counts[3] > 0:
            indicators.append("✓ קיימות ביקורות בינוניות (מציאותיות)")
        if len(set(r.reviewer_name for r in reviews)) > len(reviews) * 0.9:
            indicators.append("✓ שמות משתמשים מגוונים")
        
        # Helpful reviews
        helpful = sum(r.helpful_count for r in reviews)
        
        return ReviewQuality(
            total_reviews=total,
            verified_reviews=verified,
            suspicious_reviews=int(suspicious),
            authenticity_score=authenticity,
            helpful_reviews=helpful,
            review_balance=balance,
            sentiment_breakdown=sentiment,
            quality_indicators=indicators,
            red_flags=red_flags if red_flags else []
        )
    
    @staticmethod
    async def calculate_overall_value(
        db: AsyncSession,
        product_id: int
    ) -> ValueScore:
        """
        Calculate overall value score combining price and quality
        """
        # Get product
        result = await db.execute(
            select(Product).where(Product.id == product_id)
        )
        product = result.scalar_one_or_none()
        
        if not product:
            return ValueScore(
                product_id=product_id,
                overall_score=0,
                price_score=0,
                quality_score=0,
                trust_score=0,
                deal_urgency='none',
                recommendation="Product not found",
                confidence=0
            )
        
        # Analyze price
        price_analysis = await ValueAnalyzer.analyze_price_history(db, product_id)
        
        # Analyze reviews
        review_quality = await ValueAnalyzer.analyze_review_quality(db, product_id)
        
        # Calculate scores
        price_score = price_analysis.deal_score if price_analysis else 50
        
        quality_score = (product.rating or 3) / 5 * 100
        if review_quality:
            quality_score = quality_score * 0.7 + review_quality.authenticity_score * 0.3
        
        trust_score = review_quality.authenticity_score if review_quality else 50
        if product.store_rating:
            trust_score = trust_score * 0.7 + product.store_rating * 6
        
        # Overall score
        overall = price_score * 0.35 + quality_score * 0.35 + trust_score * 0.30
        
        # Deal urgency
        if price_analysis and price_analysis.is_all_time_low:
            urgency = 'high'
        elif price_analysis and price_score >= 80:
            urgency = 'medium'
        elif price_analysis and price_score >= 60:
            urgency = 'low'
        else:
            urgency = 'none'
        
        # Generate recommendation
        if overall >= 85 and price_analysis and price_analysis.is_all_time_low:
            recommendation = "🌟 עסקת על! מחיר היסטורי על מוצר איכותי. לקנות מיד!"
        elif overall >= 80:
            recommendation = "✨ מוצר מעולה במחיר טוב. מומלץ בחום!"
        elif overall >= 65:
            recommendation = "👍 מוצר טוב במחיר הוגן. שווה לשקול"
        elif overall >= 50:
            recommendation = "🤔 מוצר סביר. בדוק את האלטרנטיבות לפני קנייה"
        else:
            recommendation = "⚠️ לא מומלץ - יש אפשרויות טובות יותר בשוק"
        
        # Confidence based on data availability
        confidence = 0.5
        if price_analysis and len(review_quality.sentiment_breakdown) > 0:
            confidence = 0.9
        elif price_analysis:
            confidence = 0.7
        
        return ValueScore(
            product_id=product_id,
            overall_score=overall,
            price_score=price_score,
            quality_score=quality_score,
            trust_score=trust_score,
            deal_urgency=urgency,
            recommendation=recommendation,
            confidence=confidence
        )
    
    @staticmethod
    def generate_value_report(
        price_analysis: PriceAnalysis,
        review_quality: ReviewQuality,
        value_score: ValueScore
    ) -> Dict:
        """Generate comprehensive value report"""
        
        return {
            'summary': {
                'overall_score': round(value_score.overall_score, 1),
                'deal_urgency': value_score.deal_urgency,
                'recommendation': value_score.recommendation,
                'confidence': round(value_score.confidence * 100, 1)
            },
            'price_analysis': {
                'current_price': price_analysis.current_price,
                'lowest_ever': price_analysis.lowest_price,
                'average_price': round(price_analysis.average_price, 2),
                'is_all_time_low': price_analysis.is_all_time_low,
                'deal_score': round(price_analysis.deal_score, 1),
                'price_trend': price_analysis.price_trend,
                'days_since_lowest': price_analysis.days_since_lowest,
                'recommendation': price_analysis.recommendation
            },
            'quality_analysis': {
                'product_rating': round(value_score.quality_score, 1),
                'total_reviews': review_quality.total_reviews,
                'verified_reviews': review_quality.verified_reviews,
                'authenticity_score': round(review_quality.authenticity_score, 1),
                'review_balance': review_quality.review_balance,
                'sentiment_breakdown': review_quality.sentiment_breakdown,
                'quality_indicators': review_quality.quality_indicators,
                'red_flags': review_quality.red_flags
            },
            'trust_analysis': {
                'trust_score': round(value_score.trust_score, 1),
                'authentic_reviews_pct': round(
                    (review_quality.total_reviews - review_quality.suspicious_reviews) / 
                    review_quality.total_reviews * 100, 1
                ) if review_quality.total_reviews > 0 else 0
            }
        }
    
    @staticmethod
    def _create_empty_analysis() -> PriceAnalysis:
        """Create empty price analysis"""
        return PriceAnalysis(
            current_price=0,
            lowest_price=0,
            highest_price=0,
            average_price=0,
            median_price=0,
            price_volatility=0,
            days_at_current_price=0,
            days_since_lowest=0,
            is_all_time_low=False,
            is_good_deal=False,
            deal_score=0,
            recommendation="אין נתוני מחיר זמינים",
            price_trend='unknown',
            predicted_next_price=None
        )


# Export
value_analyzer = ValueAnalyzer()
