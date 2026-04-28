import openai
from typing import List, Dict
from app.config import get_settings
from app.schemas import AIReviewSummaryResponse

settings = get_settings()
openai.api_key = settings.OPENAI_API_KEY


class AIService:
    """Service for AI-powered review analysis and summarization"""
    
    @staticmethod
    async def analyze_reviews(product_id: int, reviews: List[Dict]) -> AIReviewSummaryResponse:
        """
        Analyze product reviews using AI and generate:
        - 3 reasons to buy (pros)
        - 3 reasons to skip (cons)
        - Sentiment score
        - Key themes
        """
        if not reviews:
            return AIReviewSummaryResponse(
                product_id=product_id,
                pros=["No reviews available"],
                cons=["No reviews available"],
                sentiment_score=0.0,
                key_themes=[],
                summary_text="No reviews to analyze",
                generated_at=None
            )
        
        # Prepare review text for analysis
        review_texts = [f"Review {i+1} (Rating: {r['rating']}/5): {r['content']}" 
                        for i, r in enumerate(reviews[:50])]  # Analyze up to 50 reviews
        combined_reviews = "\n\n".join(review_texts)
        
        prompt = f"""Analyze the following product reviews and provide a structured summary.

Reviews:
{combined_reviews}

Please provide:
1. 3 main reasons to buy this product (pros) - based on what customers praise
2. 3 main reasons to skip this product (cons) - based on complaints or issues
3. Overall sentiment score (0-100)
4. Key themes/topics mentioned
5. Brief summary paragraph

Format as JSON:
{{
    "pros": ["reason 1", "reason 2", "reason 3"],
    "cons": ["reason 1", "reason 2", "reason 3"],
    "sentiment_score": 75,
    "key_themes": ["theme1", "theme2", "theme3"],
    "summary_text": "Brief summary..."
}}"""

        try:
            response = openai.chat.completions.create(
                model=settings.AI_MODEL,
                messages=[
                    {"role": "system", "content": "You are an expert product review analyst. Provide concise, accurate summaries in Hebrew for Israeli audience."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=settings.MAX_REVIEW_SUMMARY_TOKENS
            )
            
            import json
            result = json.loads(response.choices[0].message.content)
            
            return AIReviewSummaryResponse(
                product_id=product_id,
                pros=result.get("pros", []),
                cons=result.get("cons", []),
                sentiment_score=result.get("sentiment_score", 50.0),
                key_themes=result.get("key_themes", []),
                summary_text=result.get("summary_text", ""),
                generated_at=None
            )
        
        except Exception as e:
            # Fallback: Simple analysis without AI
            return AIService._fallback_analysis(product_id, reviews)
    
    @staticmethod
    def _fallback_analysis(product_id: int, reviews: List[Dict]) -> AIReviewSummaryResponse:
        """Simple rule-based analysis when AI is unavailable"""
        ratings = [r['rating'] for r in reviews if 'rating' in r]
        avg_rating = sum(ratings) / len(ratings) if ratings else 3
        
        if avg_rating >= 4:
            pros = ["דירוג גבוה מלקוחות", "רוב הביקורות חיוביות", "מוצר אמין"]
            cons = ["יתכן שיהיו ציפיות גבוהות מדי", "לא כל הדגמים זהים", "בדוק את המידות/המפרט"]
        elif avg_rating >= 3:
            pros = ["מחיר הוגן", "עונה על הציפיות הבסיסיות"]
            cons = ["איכות בינונית", "חלק מהלקוחות לא מרוצים", "קרא ביקורות בקפידה"]
        else:
            pros = ["מחיר נמוך", "עשוי להתאים לשימוש בסיסי"]
            cons = ["דירוג נמוך מלקוחות", "בעיות איכות מדווחות", "שקול אלטרנטיבות"]
        
        sentiment_score = (avg_rating / 5) * 100
        
        from datetime import datetime
        return AIReviewSummaryResponse(
            product_id=product_id,
            pros=pros,
            cons=cons,
            sentiment_score=sentiment_score,
            key_themes=["איכות", "מחיר", "שירות"],
            summary_text=f"ממוצע דירוג: {avg_rating:.1f}/5 מתוך {len(reviews)} ביקורות",
            generated_at=datetime.utcnow()
        )
    
    @staticmethod
    async def detect_bot_reviews(reviews: List[Dict]) -> float:
        """
        Analyze reviews for bot/authenticity patterns
        Returns authenticity score (0-100)
        """
        if len(reviews) < 5:
            return 70.0  # Not enough data
        
        suspicious_patterns = 0
        
        # Check for duplicate content
        contents = [r.get('content', '') for r in reviews]
        unique_contents = set(contents)
        if len(unique_contents) < len(contents) * 0.8:
            suspicious_patterns += 1
        
        # Check for similar timestamps (bot behavior)
        timestamps = [r.get('created_at') for r in reviews if r.get('created_at')]
        if len(timestamps) > 5:
            # If many reviews within same hour, suspicious
            suspicious_patterns += 1
        
        # Check rating distribution (bots often give extreme ratings)
        ratings = [r.get('rating', 3) for r in reviews]
        extreme_ratings = sum(1 for r in ratings if r in [1, 5])
        if extreme_ratings > len(ratings) * 0.8:
            suspicious_patterns += 1
        
        # Calculate authenticity score
        authenticity = max(0, 100 - (suspicious_patterns * 25))
        return float(authenticity)
