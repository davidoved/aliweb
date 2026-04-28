from typing import List, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import KosherCategory, Product


class KosherService:
    """Service for Kosher Tech product curation"""
    
    KOSHER_CATEGORIES = {
        "shabbat_digital_clocks": {
            "name": "שעוני שבת דיגיטליים",
            "description": "שעונים ללא חיישני תנועה או כיבוי אוטומטי המפריע בשבת",
            "requirements": ["ללא חיישן תנועה", "תצוגה קבועה", "ללא כיבוי אוטומטי"],
            "tags": ["shabbat_clock", "digital_clock", "no_sensor"]
        },
        "shabbat_lights": {
            "name": "מנורות שבת",
            "description": "מנורות ללא חיישני תנועה המתאימות לשימוש בשבת",
            "requirements": ["ללא חיישן תנועה", "ללא חיישן אור", "הדלקה ידנית בלבד"],
            "tags": ["shabbat_light", "no_motion_sensor", "manual_switch"]
        },
        "kitchen_gadgets": {
            "name": "גאדג'טים למטבח כשר",
            "description": "מוצרי מטבח המתאימים להפרדה והכשרות",
            "requirements": ["ניתן לניקוי יסודי", "ללא חלקים בלתי נגישים", "חומרים כשרים"],
            "tags": ["kitchen", "kosher", "cleanable"]
        },
        "jewish_education": {
            "name": "טכנולוגיה לחינוך יהודי",
            "description": "מוצרים ללימוד תורה וחינוך יהודי",
            "requirements": ["תוכן יהודי", "לימודי קודש", "מתאים למשפחות דתיות"],
            "tags": ["jewish_education", "torah", "limudei_kodesh"]
        },
        "modest_tech": {
            "name": "טכנולוגיה צנועה",
            "description": "מוצרים תומכי צניעות כמו מסנני תוכן וטלפונים כשרים",
            "requirements": ["מסנן תוכן", "אינטרנט מסונן", "אפליקציות מוגבלות"],
            "tags": ["kosher_phone", "content_filter", "modest"]
        }
    }
    
    @staticmethod
    async def init_kosher_categories(db: AsyncSession):
        """Initialize default kosher categories"""
        for key, data in KosherService.KOSHER_CATEGORIES.items():
            existing = await db.execute(
                select(KosherCategory).where(KosherCategory.name == data["name"])
            )
            if existing.scalar_one_or_none() is None:
                category = KosherCategory(
                    name=data["name"],
                    description=data["description"],
                    halachic_requirements=data["requirements"],
                    product_tags=data["tags"]
                )
                db.add(category)
        await db.commit()
    
    @staticmethod
    async def get_kosher_products(
        db: AsyncSession,
        category: str = None,
        min_price: float = None,
        max_price: float = None
    ) -> List[Product]:
        """Get products filtered by kosher categories"""
        query = select(Product).where(Product.kosher_tags != [])
        
        if category:
            kosher_cat = KosherService.KOSHER_CATEGORIES.get(category)
            if kosher_cat:
                # Filter by tags
                tags = kosher_cat["tags"]
                query = query.where(Product.kosher_tags.contains(tags))
        
        if min_price:
            query = query.where(Product.price >= min_price)
        if max_price:
            query = query.where(Product.price <= max_price)
        
        result = await db.execute(query)
        return result.scalars().all()
    
    @staticmethod
    def analyze_kosher_suitability(product_title: str, description: str, specs: dict) -> Dict:
        """Analyze if a product meets kosher/halachic requirements"""
        text = f"{product_title} {description}".lower()
        matched_categories = []
        
        for key, category in KosherService.KOSHER_CATEGORIES.items():
            score = 0
            matched_requirements = []
            
            for tag in category["tags"]:
                if tag.lower() in text:
                    score += 1
            
            # Check specs for sensors
            if key == "shabbat_digital_clocks" or key == "shabbat_lights":
                if specs.get("motion_sensor"):
                    score = 0  # Automatic disqualification
                if specs.get("auto_shutoff"):
                    score = 0
            
            if score > 0:
                matched_categories.append({
                    "category": category["name"],
                    "confidence": min(100, score * 25),
                    "requirements_met": matched_requirements
                })
        
        return {
            "is_kosher_compatible": len(matched_categories) > 0,
            "matched_categories": matched_categories,
            "recommendations": KosherService._get_recommendations(matched_categories)
        }
    
    @staticmethod
    def _get_recommendations(matched_categories: List[Dict]) -> List[str]:
        """Generate recommendations based on kosher analysis"""
        recommendations = []
        
        for cat in matched_categories:
            if cat["category"] == "שעוני שבת דיגיטליים":
                recommendations.append("וודא שהשעון אינו מכבה את התצוגה באופן אוטומטי")
            elif cat["category"] == "מנורות שבת":
                recommendations.append("בדוק שהמנורה אינה מכילה חיישני תנועה או אור")
            elif cat["category"] == "גאדג'טים למטבח כשר":
                recommendations.append("נקה היטב את המוצר לפני השימוש הראשון")
        
        return recommendations
    
    @staticmethod
    def tag_product_kosher(product: Product) -> List[str]:
        """Automatically assign kosher tags to a product"""
        tags = []
        text = f"{product.title} {product.description or ''}".lower()
        
        # Shabbat clock indicators
        if any(word in text for word in ["shabbat", "שבת", "sabbath", "clock"]):
            if "motion" not in text and "sensor" not in text:
                tags.append("shabbat_clock")
        
        # Kosher phone indicators
        if any(word in text for word in ["kosher phone", "kosherphone", "טלפון כשר"]):
            tags.append("kosher_phone")
        
        # Kitchen gadgets
        if any(word in text for word in ["kitchen", "מטבח", "utensil", "כלי מטבח"]):
            tags.append("kitchen_kosher")
        
        return tags
