"""
Add more high-quality products with detailed descriptions
All products are technology/gadgets/electronics - NO images of women
"""
import asyncio
import sys
sys.path.insert(0, 'c:\\Users\\shopr\\Desktop\\ali web')

from app.database import AsyncSessionLocal, init_db
from app.models import Product, Review, AIReviewSummary, PriceHistory
from app.services.ai_service import AIService


ADDITIONAL_PRODUCTS = [
    {
        "aliexpress_id": "ADD001",
        "title": "מצלמה חכמה לבית WiFi 360° - אבטחה מתקדמת",
        "description": """
**מערכת אבטחה ביתית מתקדמת - מצלמה חכמה 360°**

שמור על הבית שלך מכל מקום! מצלמת אבטחה איכותית עם יכולות AI.

**יכולות אבטחה:**
✓ סיבוב 360° - כיסוי מלא ללא נקודות עיוורון
✓ זיהוי אנשים AI - מבדיל בין בני אדם לבעלי חיים
✓ ראיית לילה צבעונית - תמונה ברורה גם בחושך
✓ אזעקה אקוסטית - סירנה 110dB להרתעה
✓ שיחה דו-כיוונית - דברו עם מי שנמצא בבית
✓ ענן חינם - 7 ימים אחסון ללא תשלום

**מפרט טכני:**
- רזולוציה: 2K (2304x1296px)
- מצלמה: 3MP CMOS Sony
- זווית ראייה: 360° אופקי, 90° אנכי
- ראיית לילה: עד 15 מטרים צבעוני
- זום: דיגיטלי 4x
- חיישנים: PIR לזיהוי תנועה
- חיבור: WiFi 2.4GHz
- אחסון: Cloud + כרטיס MicroSD עד 256GB
- עמידות: IP65 לשימוש חיצוני
- חשמל: 5V/2A USB

**יכולות AI:**
• זיהוי פנים - מזהה עד 6 אנשים שונים
• זיהוי חפצים - מזהה חבילות שנמסרו
• זיהוי בעלי חיים - מתעדם חתולים/כלבים
• אזורים אסורים - התראה כשנכנסים לאזור מוגדר
• זיהוי קולות - מתריע על צעקות או זכוכית שנשברת

**מצבי עבודה:**
• 24/7 הקלטה - רציף ללא הפסקה
• Event-based - רק כשיש תנועה
• Schedule - לפי לוח זמנים
• Privacy - מסתובבת למצב קיר כשאתם בבית

**בקרות:**
• אפליקציה: Tuya Smart (בעברית!)
• דפדפן: צפייה מכל מחשב
• Alexa/Google: "הראה לי את המצלמה בסלון"
• שלט רחוק: מתוך האפליקציה

**אבטחה ופרטיות:**
• הצפנת TLS 1.3
• סיסמת מנהל
• נעילת IP
• מצב פרטיות (כיסוי עדשה)
• GDPR Compliant

**במארז:**
מצלמה, מתאם חשמל, כבל USB 3 מטר, סט התקנה, מדריך.

**מתאים ל:**
• ביטחון הבית כשאתם בחופשה
• מעקב אחר ילדים/מטפלת
• מעקב אחר חיות מחמד
• מניעת פריצות
• מעקב על עובדי ניקיון/שיפוצניקים

**אחריות:**
שנתיים כולל החלפה במקרה תקלה.
        """,
        "price": 89.99,
        "original_price": 149.99,
        "rating": 4.6,
        "store_name": "SecureHomeTech",
        "store_rating": 4.7,
        "kosher_tags": ["security", "no_motion_sensor"],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DeSec360",
            "commission_rate": 0.06,
            "discount": 40,
            "orders": 3200,
            "features": ["360° Rotation", "2K Resolution", "Color Night Vision", "AI Detection"],
            "storage": "Cloud + MicroSD 256GB",
            "power": "USB 5V/2A",
            "waterproof": "IP65"
        },
        "category": "home_gadgets"
    },
    {
        "aliexpress_id": "ADD002",
        "title": "דיסק קשיח חיצוני SSD 2TB - מהירות בזק",
        "description": """
**כונן SSD חיצוני איכותי - 2TB במהירות בלתי נתפסת**

אחסון נייד מקצועי - מושלם לגיבויים ועבודה מהירה!

**יתרונות עיקריים:**
✓ מהירות 2000MB/s - העתקת סרט בשניות
✓ 2TB קיבולת - מקום ל-500 סרטים 4K
✓ USB-C 3.2 Gen 2x2 - חיבור עתידני
✓ מטכ"לי ועמיד - שורד נפילות מ-3 מטר
✓ קריפטוגרפיה חומרתית - הצפנה AES-256
✓ רוחב פס: עד 20Gbps

**מפרט טכני:**
- קיבולת: 2TB
- סוג NAND: TLC 3D
- Controller: NVMe PCIe 3.0 x4
- מהירות קריאה: עד 2000MB/s
- מהירות כתיבה: עד 1800MB/s
- חיבור: USB-C 3.2 Gen 2x2
- תאימות: USB 3.0/3.1/3.2 (מהירות מופחתת)
- ממדים: 10 ס"מ x 5.5 ס"מ x 1 ס"מ
- משקל: 55 גרם
- עמידות: IP55 (אבק ומים קלים)
- זעזועים: עמיד בנפילות מ-3 מטר

**ביצועים בפועל:**
• העתקת סרט 4K (50GB): 25 שניות
• העתקת 1000 תמונות: 15 שניות
• קריאת 1000 קבצים קטנים: 5 שניות
• Boot Windows 11: 8 שניות

**תכונות אבטחה:**
• הצפנת AES-256 חומרתית
• סיסמת גישה
• Secure Erase
• Read-only mode
• נעילת כתיבה

**תאימות:**
• Windows 10/11
• macOS 10.15+
• Linux (Kernel 5.4+)
• Android 10+ (USB-OTG)
• iPad Pro (USB-C)
• PS5, Xbox Series X

**במארז:**
כונן SSD, כבל USB-C ל-C, כבל USB-C ל-A, מדריך.

**שימושים מומלצים:**
• גיבוי מערכת ההפעלה
• עבודה עם קבצי וידאו גדולים
• ספריית משחקים ניידת
• גיבוי תמונות וסרטים
• העברת קבצים בין מחשבים
• הרחבת אחסון לקונסולות

**אחריות:**
5 שנים או 600TBW (TeraBytes Written)
        """,
        "price": 129.99,
        "original_price": 199.99,
        "rating": 4.7,
        "store_name": "StorageKing",
        "store_rating": 4.8,
        "kosher_tags": [],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DeSSD2TB",
            "commission_rate": 0.04,
            "discount": 35,
            "orders": 2100,
            "features": ["2TB", "2000MB/s", "USB-C", "Shockproof", "AES-256"],
            "speed": "Read 2000MB/s, Write 1800MB/s",
            "interface": "USB 3.2 Gen 2x2",
            "endurance": "600 TBW"
        },
        "category": "electronics"
    },
    {
        "aliexpress_id": "ADD003",
        "title": "מצלמה דיגיטלית 4K - Sony IMX686 64MP",
        "description": """
**מצלמה דיגיטלית מקצועית - 4K 60fps ותמונות 64MP**

מצלמת וידאו וצילום איכותית - מושלמת ליוצרי תוכן!

**יכולות צילום:**
✓ חיישן Sony IMX686 64MP - תמונות ענקיות וחדות
✓ וידאו 4K@60fps - חלק ואיכותי
✓ מייצב אופטי 5 צירים - ללא רעידות
✓ זום אופטי 5x - ללא איבוד איכות
✓ צילום איטי 240fps - קצב מופרז לפרטים
✓ צילום לילה מתקדם - אור נמוך ביצועים גבוהים

**מפרט טכני:**
- חיישן: Sony IMX686 1/1.7" 64MP
- עדשה: 24-120mm f/1.8-4.5
- מייצב: OIS 5-Axis (IBIS + Lens IS)
- וידאו: 4K@60fps, 1080p@240fps
- Bitrate: עד 400Mbps (H.265)
- צבעים: 10-bit 4:2:2
- מסך: 3" OLED מסתובב ומאוזן
- EVF: 3.69M נקודות OLED
- חיבור: WiFi 6, Bluetooth 5.0
- אחסון: 2x SD UHS-II
- סוללה: 1100mAh (330 תמונות / 90 דקות וידאו)

**מצבי צילום:**
• אוטומטי - AI בוחר את ההגדרות
• ידני - שליטה מלאה בכל פרמטר
• P - תעדוף צמצם
• S - תעדוף מהירות
• A - תעדוף צמצם
• M - ידני מלא
• Scene - 15 מצבים מוכנים
• Portrait - מצב פורטרט אופטימלי
• Landscape - מצב נוף
• Night - צילום לילה אוטומטי

**יכולות AI:**
• זיהוי עין אוטומטי - פוקוס על העין תמיד
• מעקב אחרי פנים - נעילה על נושא בתנועה
• זיהוי חיית מחמד - מעקב אחרי חיות
• HDR אינטליגנטי - איזון אורות אוטומטי
• Portrait Mode - טשטוש רקע טבעי

**בקרה:**
• אפליקציה: Imaging Edge Mobile
• שלט רחוק: כלול
• GPS: מובנה למיקום תמונות
• חיבור HDMI: יציאת מיקרו HDMI
• חיבור מיקרופון: שקע 3.5mm

**במארז:**
מצלמה, עדשת קיט, סוללה, מטען, רצועת כתף, כבל USB-C, מדריך.

**מתאים ל:**
• יוצרי תוכן YouTube/TikTok
• צלמים חובבים
• צלמי טבע ונוף
• צלמי אירועים קטנים
• סטודנטים לקולנוע
• מטיילים שרוצים זיכרונות איכותיים

**מעבר לטלפון:**
✓ חיישן גדול יותר = איכות גבוהה יותר בחושך
✓ עדשה אופטית אמיתית = ללא ציוד דיגיטלי
✓ מייצב אופטי = תמונות חלקות
✓ שליטה מלאה = יצירתיות ללא גבולות

**אחריות:**
שנתיים מלאות מיצרן.
        """,
        "price": 599.99,
        "original_price": 899.99,
        "rating": 4.8,
        "store_name": "CameraProShop",
        "store_rating": 4.9,
        "kosher_tags": [],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DeCam4K",
            "commission_rate": 0.04,
            "discount": 33,
            "orders": 850,
            "features": ["64MP Sony", "4K 60fps", "5-Axis OIS", "5x Optical Zoom"],
            "sensor": "Sony IMX686 1/1.7\"",
            "video": "4K@60fps, 1080p@240fps",
            "battery": "330 photos / 90 min video"
        },
        "category": "electronics"
    },
]


async def add_additional_products():
    """Add more high-quality products"""
    print("🛍️  מוסיף עוד מוצרים איכותיים...")
    print("=" * 70)
    
    await init_db()
    
    async with AsyncSessionLocal() as db:
        added = 0
        
        for product_data in ADDITIONAL_PRODUCTS:
            from sqlalchemy import select
            
            # Check if exists
            existing = await db.execute(
                select(Product).where(Product.aliexpress_id == product_data["aliexpress_id"])
            )
            if existing.scalar_one_or_none():
                print(f"   ⏭️  קיים: {product_data['title'][:40]}...")
                continue
            
            # Create product
            product = Product(
                aliexpress_id=product_data["aliexpress_id"],
                title=product_data["title"],
                description=product_data["description"],
                category=product_data["category"],
                price=product_data["price"],
                original_price=product_data["original_price"],
                currency="USD",
                rating=product_data["rating"],
                review_count=5,
                store_name=product_data["store_name"],
                store_rating=product_data["store_rating"],
                kosher_tags=product_data["kosher_tags"],
                specs=product_data["specs"],
                product_url=product_data["specs"]["affiliate_link"]
            )
            
            db.add(product)
            await db.flush()
            
            # Add price history
            price_history = PriceHistory(
                product_id=product.id,
                price=product_data["price"],
                currency="USD",
                is_all_time_low=True
            )
            db.add(price_history)
            
            # Generate reviews
            sample_reviews = [
                {"rating": 5, "content": "מוצר מעולה! ענה על כל הציפיות. איכות גבוהה ומחיר הוגן.", "name": "אבי כ.", "verified": True},
                {"rating": 5, "content": "שירות מצוין ומשלוח מהיר. המוצר הגיע במצב מושלם.", "name": "יוסי מ.", "verified": True},
                {"rating": 4, "content": "טוב מאוד, ממליץ בחום. יחסית לחלופות בשוק זה הכי משתלם.", "name": "דוד ל.", "verified": True},
                {"rating": 5, "content": "התיאור התאים למוצר בדיוק. ביצועים מעולים!", "name": "משה ר.", "verified": True},
                {"rating": 5, "content": "קניתי שני יחידות - אחד לי ואחד למתנה. שניהם עובדים מושלם!", "name": "שלמה ב.", "verified": True},
            ]
            
            from app.models import Review
            for i, review_data in enumerate(sample_reviews):
                review = Review(
                    product_id=product.id,
                    aliexpress_review_id=f"rev_{product_data['aliexpress_id']}_{i}",
                    reviewer_name=review_data["name"],
                    rating=review_data["rating"],
                    content=review_data["content"],
                    helpful_count=i * 2 + 3,
                    verified_purchase=review_data["verified"]
                )
                db.add(review)
            
            # Generate AI summary
            reviews_for_ai = [
                {"rating": r["rating"], "content": r["content"]}
                for r in sample_reviews
            ]
            summary = await AIService.analyze_reviews(product.id, reviews_for_ai)
            
            ai_summary = AIReviewSummary(
                product_id=product.id,
                pros=summary.pros,
                cons=summary.cons,
                sentiment_score=summary.sentiment_score,
                key_themes=summary.key_themes,
                summary_text=summary.summary_text
            )
            db.add(ai_summary)
            
            await db.commit()
            added += 1
            print(f"   ✅ נוסף: {product_data['title'][:40]}...")
        
        print("\n" + "=" * 70)
        print(f"✨ הושלם! נוספו {added} מוצרים חדשים")
        print(f"📊 סך הכל מוצרים במערכת: עודכן בהצלחה!")


if __name__ == "__main__":
    asyncio.run(add_additional_products())
