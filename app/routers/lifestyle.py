from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.services.lifestyle_curator import (
    LifestyleCurator,
    LifestyleCategory
)

router = APIRouter()


@router.get("/curated/{category}")
async def get_curated_collection(
    category: str,
    standard_level: str = "standard",
    min_trust_score: float = 70.0,
    db: AsyncSession = Depends(get_db)
):
    """
    Get curated products for a specific lifestyle category
    
    Categories:
    - **kosher_tech**: טכנולוגיה כשרה (שעוני שבת, מנורות ללא חיישנים)
    - **kosher_kitchen**: מטבח כשר (מוצרים ניתנים להכשרה)
    - **modest_tech**: טכנולוגיה צנועה (מסנני תוכן)
    
    Standard Levels:
    - **strict**: תו תקן קפדני
    - **standard**: תו תקן רגיל
    """
    try:
        lifestyle_category = LifestyleCategory(category)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid category. Valid options: {[c.value for c in LifestyleCategory]}"
        )
    
    # Curate products
    verifications = await LifestyleCurator.curate_products(
        db, lifestyle_category, standard_level, min_trust_score
    )
    
    # Get full product details
    from sqlalchemy import select
    from app.models import Product
    
    product_ids = [v.product_id for v in verifications]
    result = await db.execute(
        select(Product).where(Product.id.in_(product_ids))
    )
    products = result.scalars().all()
    
    # Generate collection
    collection = LifestyleCurator.generate_curated_collection(
        verifications, products, lifestyle_category, standard_level
    )
    
    return collection


@router.get("/categories")
async def get_lifestyle_categories():
    """Get all available lifestyle categories with standards"""
    return {
        "categories": [
            {
                "id": "kosher_tech",
                "name": "✡️ טכנולוגיה כשרה",
                "description": "מוצרים מותאמים לשומרי מצוות ושבת",
                "icon": "✡️",
                "standards": [
                    {
                        "level": "strict",
                        "name": "תו תקן כשר קפדני",
                        "badge": "🏆 תו תקן קפדני",
                        "description": "מוצרים המותאמים בקפדנות לשומרי מצוות - אישור רבני",
                        "requirements": [
                            "ללא חיישני תנועה בשום צורה",
                            "ללא כיבוי אוטומטי של תצוגה",
                            "תצוגה קבועה או שליטה ידנית בלבד",
                            "בדיקה והיתר על ידי רבנים"
                        ]
                    },
                    {
                        "level": "standard",
                        "name": "כשר לשבת",
                        "badge": "✓ כשר לשבת",
                        "description": "מוצרים המותאמים לשימוש בשבת לפי דעת רוב הפוסקים",
                        "requirements": [
                            "ללא חיישני תנועה פעילים",
                            "תצוגה קבועה או ניתנת להשבתה לפני שבת",
                            "ללא כיבוי אוטומטי מפריע"
                        ]
                    }
                ],
                "examples": [
                    "שעוני שבת דיגיטליים",
                    "מנורות LED ללא חיישנים",
                    "טיימרים למטבח",
                    "מצלמות אבטחה ללא motion detection"
                ]
            },
            {
                "id": "kosher_kitchen",
                "name": "🍽️ מטבח כשר",
                "description": "מוצרי מטבח העומדים בדרישות הכשרות",
                "icon": "🍽️",
                "standards": [
                    {
                        "level": "strict",
                        "name": "תו תקן מטבח כשר",
                        "badge": "🏆 מטבח כשר",
                        "description": "מוצרים העומדים בדרישות הכשרות המחמירות",
                        "requirements": [
                            "ניתן לניקוי יסודי ללא חלקים נסתרים",
                            "ללא חלקי פלסטיק בלתי ניתנים להפרדה",
                            "חומרים כשרים בלבד",
                            "אישור כשרות מטעם מוכר"
                        ]
                    }
                ],
                "examples": [
                    "פלטות שבת איכותיות",
                    "כלי מטבח ניתנים להכשרה",
                    "טיימרים דיגיטליים למטבח",
                    "מכשירי מטבח ללא חלקים מסתירים"
                ]
            },
            {
                "id": "modest_tech",
                "name": "🛡️ טכנולוגיה צנועה",
                "description": "טכנולוגיה בטוחה עם מסנני תוכן ואבטחה",
                "icon": "🛡️",
                "standards": [
                    {
                        "level": "standard",
                        "name": "טכנולוגיה בטוחה",
                        "badge": "🛡️ טכנולוגיה בטוחה",
                        "description": "מוצרי טכנולוגיה תומכי צניעות ואבטחה",
                        "requirements": [
                            "מסנן תוכן מובנה או ניתן להתקנה",
                            "אינטרנט מסונן או ללא אינטרנט",
                            "אפליקציות מוגבלות ומבוקרות",
                            "ללא מצלמה או עם כיסוי מצלמה"
                        ]
                    }
                ],
                "examples": [
                    "טלפונים כשרים (Kosher Phone)",
                    "מחשבים עם מסנני תוכן",
                    "טאבלטים לימודיים מוגבלים",
                    "רמקולים חכמים ללא צג"
                ]
            }
        ]
    }


@router.get("/verify/{product_id}")
async def verify_product_lifestyle(
    product_id: int,
    category: str = "kosher_tech",
    standard: str = "standard",
    db: AsyncSession = Depends(get_db)
):
    """Verify a specific product against lifestyle standards"""
    from sqlalchemy import select
    from app.models import Product
    
    result = await db.execute(
        select(Product).where(Product.id == product_id)
    )
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    try:
        lifestyle_cat = LifestyleCategory(category)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid category")
    
    from app.services.lifestyle_curator import LifestyleStandard
    lifestyle_standard = LifestyleCurator.LIFESTYLE_STANDARDS.get(
        lifestyle_cat, {}
    ).get(standard)
    
    if not lifestyle_standard:
        raise HTTPException(status_code=400, detail="Invalid standard level")
    
    # Verify product
    verification = await LifestyleCurator._verify_product(
        product, lifestyle_standard, lifestyle_cat
    )
    
    return {
        "product_id": product_id,
        "product_name": product.title,
        "category": category,
        "standard": standard,
        "is_approved": verification.is_approved,
        "certification_level": verification.certification_level,
        "trust_score": round(verification.trust_score, 1),
        "passed_checks": verification.passed_checks,
        "failed_checks": verification.failed_checks,
        "badge": LifestyleCurator._get_certification_badge(lifestyle_cat, standard)
    }
