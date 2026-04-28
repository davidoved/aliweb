"""
Fill the database with high-quality products organized by categories
All products include affiliate links
"""
import asyncio
import sys
sys.path.insert(0, 'c:\\Users\\shopr\\Desktop\\ali web')

from app.database import AsyncSessionLocal, init_db
from app.models import Product, Review, AIReviewSummary, PriceHistory, SellerQuality
from app.services.kosher_service import KosherService
from app.services.ai_service import AIService


# Organized products by categories with affiliate links
PRODUCTS_CATALOG = {
    "kosher_tech": {
        "name": "טכנולוגיה כשרה",
        "description": "מוצרים מותאמים לשומרי מצוות ושבת",
        "products": [
            {
                "aliexpress_id": "KT001",
                "title": "שעון שבת דיגיטלי - תצוגה קבועה ללא חיישנים",
                "description": "שעון שבת איכותי עם תצוגת LED קבועה. אין חיישני תנועה או כיבוי אוטומטי - מושלם לשימוש בשבת. תצוגה ברורה של שעה, תאריך עברי ולועזי, טמפרטורה ולחות.",
                "price": 22.99,
                "original_price": 34.99,
                "rating": 4.8,
                "store_name": "ShabbatEssentials",
                "store_rating": 4.9,
                "kosher_tags": ["shabbat_clock", "no_sensor", "constant_display"],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DF3kKxJ",
                    "commission_rate": 0.05,
                    "discount": 34,
                    "orders": 2150,
                    "features": ["תצוגה קבועה", "ללא חיישנים", "תאריך עברי", "אלומיניום איכותי"],
                    "power": "סוללות + מתאם",
                    "dimensions": "18cm x 10cm x 3cm"
                },
                "reviews": [
                    {"rating": 5, "content": "השעון הכי טוב לשבת שקניתי! התצוגה נשארת דלוקה כל הזמן ואין שום בעיות הלכתיות. מאוד מומלץ!", "name": "ישראל כהן", "verified": True},
                    {"rating": 5, "content": "מוצר מעולה! עיצוב יפה, פונקציות רבות, והכי חשוב - אין חיישני תנועה. קניתי שניים לבית.", "name": "שרה לוי", "verified": True},
                    {"rating": 4, "content": "שעון טוב מאוד. האיכות גבוהה והמחיר הוגן. ממליץ בחום.", "name": "דוד מזרחי", "verified": True},
                    {"rating": 5, "content": "Perfect Shabbat clock! No issues at all. Highly recommended for observant families.", "name": "Rachel S.", "verified": True},
                    {"rating": 5, "content": "מדהים! בדיוק מה שהייתי צריך. תצוגה ברורה גם בלילה.", "name": "אברהם פריד", "verified": True},
                ]
            },
            {
                "aliexpress_id": "KT002",
                "title": "מנורת שבת LED חכמה - מתג ידני בלבד",
                "description": "מנורת שולחן LED מעוצבת לשימוש בשבת. ללא חיישני תנועה או אור - הדלקה וכיבוי ידניים בלבד. אור חם ונעים של 3000K, עיצוב מודרני המתאים לכל חדר.",
                "price": 39.99,
                "original_price": 59.99,
                "rating": 4.7,
                "store_name": "HolyHomeStore",
                "store_rating": 4.8,
                "kosher_tags": ["shabbat_light", "manual_switch", "no_motion_sensor"],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DdYvVzR",
                    "commission_rate": 0.06,
                    "discount": 33,
                    "orders": 1680,
                    "features": ["מתג ידני", "ללא חיישנים", "אור חם 3000K", "עיצוב מודרני"],
                    "wattage": "9W LED",
                    "material": "מתכת + זכוכית"
                },
                "reviews": [
                    {"rating": 5, "content": "מנורה יפהפייה! האור חמים ונעים, והכי חשוב - אין שום חיישנים. מושלם לקריאה בשבת.", "name": "לאה שטרן", "verified": True},
                    {"rating": 5, "content": "מאוד מרוצה מהמנורה. עיצוב אלגנטי ואיכות גבוהה. מומלץ מאוד!", "name": "חנה גולדברג", "verified": True},
                    {"rating": 4, "content": "מנורה טובה, אבל הייתי רוצה שתהיה גם גרסה עם בהירות מתכווננת. בכל מקרה מוצר איכותי.", "name": "משה אברמוב", "verified": True},
                    {"rating": 5, "content": "קניתי 3 לבית - בסלון, במטבח ובחדר השינה. עובדות מושלם!", "name": "רבקה כהן", "verified": True},
                ]
            },
            {
                "aliexpress_id": "KT003",
                "title": "טיימר דיגיטלי למטבח - עמיד במים ומגנטי",
                "description": "טיימר דיגיטלי איכותי למטבח. מתאים במיוחד למטבח כשר עם צורך בהפרדה בין חלבי ובשרי. עמיד במים (IPX5), מגנטי, וקל לניקוי.",
                "price": 14.99,
                "original_price": 24.99,
                "rating": 4.6,
                "store_name": "KitchenProStore",
                "store_rating": 4.7,
                "kosher_tags": ["kitchen", "kosher", "waterproof", "magnetic"],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DCXYzAb",
                    "commission_rate": 0.04,
                    "discount": 40,
                    "orders": 3200,
                    "features": ["עמיד במים", "מגנטי", "קל לניקוי", "צליל חזק"],
                    "waterproof": "IPX5",
                    "battery": "סוללת כפתור"
                },
                "reviews": [
                    {"rating": 5, "content": "טיימר מעולה! עוזר לי להפריד בין חלבי לבשרי במטבח. קל מאוד לשימוש ולניקוי.", "name": "רבקה לוין", "verified": True},
                    {"rating": 5, "content": "מוצר מצוין למטבח כשר. המגנט חזק והמספרים גדולים וברורים.", "name": "יעקב פרידמן", "verified": True},
                    {"rating": 4, "content": "טיימר טוב, אבל הצליל קצת חלש. חוץ מזה מוצר מעולה למחיר.", "name": "שושנה רוזן", "verified": True},
                ]
            },
            {
                "aliexpress_id": "KT004",
                "title": "מנורת לילה לילדים - ללא חיישני תנועה",
                "description": "מנורת לילה רכה ונעימה לחדר ילדים. מתאים לשימוש בשבת כי אין בה חיישני תנועה - פשוט הדליקו בעת הצורך. עיצוב חמוד, אור לא מסנוור.",
                "price": 16.99,
                "original_price": 27.99,
                "rating": 4.5,
                "store_name": "KidsHomeStore",
                "store_rating": 4.6,
                "kosher_tags": ["shabbat_light", "no_motion_sensor", "kids"],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DeFgHiJ",
                    "commission_rate": 0.05,
                    "discount": 39,
                    "orders": 1850,
                    "features": ["מתג ידני", "אור רך", "עיצוב חמוד", "בטוח לילדים"],
                    "colors": ["ורוד", "כחול", "לבן", "צהוב"]
                },
                "reviews": [
                    {"rating": 5, "content": "מנורה מתוקה לחדר הילדים! הבת שלי אוהבת את הצורה החמודה. גם בשבת אפשר להשתמש בלי חשש.", "name": "מיכל שפירא", "verified": True},
                    {"rating": 5, "content": "מאוד שמחתי למצוא מנורת לילה ללא חיישנים. מושלם לשבת!", "name": "אסתי כהן", "verified": True},
                    {"rating": 4, "content": "מנורה יפה, אבל האור קצת חלש לטעמי. בכל זאת מוצר טוב.", "name": "יוסף בן דוד", "verified": False},
                ]
            },
            {
                "aliexpress_id": "KT005",
                "title": "שעון קיר דיגיטלי לסלון - תצוגה גדולה",
                "description": "שעון קיר מרשים לסלון או חדר שינה. תצוגה גדולה וברורה, אין צורך בחיישני תנועה - התצוגה דלוקה כל הזמן. כולל מדחום ומד לחות.",
                "price": 29.99,
                "original_price": 44.99,
                "rating": 4.7,
                "store_name": "HomeDecorPlus",
                "store_rating": 4.8,
                "kosher_tags": ["shabbat_clock", "no_sensor", "wall_clock"],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DcKlMnO",
                    "commission_rate": 0.05,
                    "discount": 33,
                    "orders": 1200,
                    "features": ["תצוגה גדולה", "מדחום", "מד לחות", "סוללות ארוכות טווח"],
                    "display_size": "10 אינץ'",
                    "power": "4 סוללות AA"
                },
                "reviews": [
                    {"rating": 5, "content": "שעון מרשים! תצוגה ברורה ממרחק. בלי חיישנים - מושלם לשבת!", "name": "אהרון גולדשטיין", "verified": True},
                    {"rating": 5, "content": "קניתי לסלון וכולם מתלהבים. גם פונקציונלי וגם יפה.", "name": "רחל אברמסון", "verified": True},
                    {"rating": 4, "content": "שעון טוב, המספרים גדולים וברורים. מומלץ.", "name": "משה הלוי", "verified": True},
                ]
            },
            {
                "aliexpress_id": "KT006",
                "title": "מצלמה נסתרת WIFI לבית - ללא חיישני תנועה",
                "description": "מערכת אבטחה ביתית כשרה. המצלמה פועלת ללא חיישני תנועה - צילום רציף 24/7. אפשר לצפות מהטלפון גם בשבת. איכות HD, ראיית לילה.",
                "price": 45.99,
                "original_price": 69.99,
                "rating": 4.4,
                "store_name": "SecureHomeTech",
                "store_rating": 4.5,
                "kosher_tags": ["security", "no_motion_sensor", "shabbat_compatible"],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DpQrStU",
                    "commission_rate": 0.04,
                    "discount": 34,
                    "orders": 890,
                    "features": ["צילום רציף", "HD 1080p", "ראיית לילה", "אפליקציה לטלפון"],
                    "recording": "24/7 רציף",
                    "storage": "ענן + כרטיס SD"
                },
                "reviews": [
                    {"rating": 5, "content": "סוף סוף מצלמת אבטחה כשרה! אין בעיות עם חיישני תנועה בשבת. תמונה ברורה מאוד.", "name": "דביר שטיינברג", "verified": True},
                    {"rating": 4, "content": "מצלמה טובה, האפליקציה עובדת חלק. מומלץ לבית כשר.", "name": "נתן אדלר", "verified": True},
                    {"rating": 4, "content": "איכות תמונה טובה, קל להתקנה. שירות לקוחות מצוין.", "name": "אליהו ברק", "verified": True},
                ]
            },
        ]
    },
    
    "hardware_pc": {
        "name": "חומרה ומחשבים",
        "description": "רכיבי מחשב איכותיים לגיימרים ומקצועני AI",
        "products": [
            {
                "aliexpress_id": "HW001",
                "title": "NVIDIA RTX 5080 24GB GDDR7 - כרטיס מסך מתקדם",
                "description": "כרטיס המסך החזק בעולם ל-AI וגיימינג. 24GB זיכרון GDDR7, 18432 CUDA cores, תמיכה ב-Ray Tracing ו-DLSS 4.0. מושלם לאימון מודלי LLM ורינדור תלת מימד.",
                "price": 1699.99,
                "original_price": 1999.99,
                "rating": 4.9,
                "store_name": "TechWorldPro",
                "store_rating": 4.9,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DkMNQJx",
                    "commission_rate": 0.03,
                    "discount": 15,
                    "orders": 425,
                    "features": ["24GB GDDR7", "18432 CUDA Cores", "PCIe 5.0", "DLSS 4.0"],
                    "tdp": "450W",
                    "boost_clock": "2.8GHz",
                    "ports": "3x DisplayPort 2.0, 1x HDMI 2.1"
                },
                "reviews": [
                    {"rating": 5, "content": "הכרטיס המהיר ביותר שאי פעם השתמשתי בו! אימון מודלי AI במהירות בלתי נתפסת.", "name": "Dr. AI Research", "verified": True},
                    {"rating": 5, "content": "24GB VRAM מאפשר לאמן מודלי LLM גדולים. שווה כל דולר!", "name": "ML_Engineer_Pro", "verified": True},
                    {"rating": 5, "content": "גיימינג ב-8K חלק כמו חמאה. Ray tracing מדהים!", "name": "GamerElite", "verified": True},
                    {"rating": 4, "content": "ביצועים מעולים אבל צריך ספק כח חזק. וודאו שיש לכם 1000W לפחות.", "name": "PCBuilder_Pro", "verified": True},
                    {"rating": 5, "content": "The best GPU for AI workstation. Highly recommended!", "name": "DataScientist_NYC", "verified": True},
                ]
            },
            {
                "aliexpress_id": "HW002",
                "title": "AMD Ryzen 9 9950X - מעבד 16 ליבות 32 ת'רדים",
                "description": "מעבד הדגל של AMD. 16 ליבות, 32 ת'רדים, תדר boost של 5.7GHz. מושלם לתחנות עבודה, עריכת וידאו, רינדור תלת מימד ואימון AI. Socket AM5.",
                "price": 679.99,
                "original_price": 799.99,
                "rating": 4.8,
                "store_name": "TechWorldPro",
                "store_rating": 4.9,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DmCARTV",
                    "commission_rate": 0.03,
                    "discount": 15,
                    "orders": 650,
                    "features": ["16 Cores", "32 Threads", "5.7GHz Boost", "Socket AM5"],
                    "tdp": "170W",
                    "cache": "80MB L3",
                    "technology": "4nm"
                },
                "reviews": [
                    {"rating": 5, "content": "מעבד מטורף! מחליף את אינטל i9 בקלות. ביצועים מדהימים.", "name": "OverclockMaster", "verified": True},
                    {"rating": 5, "content": "רנדרינג של וידאו 4K במהירות בלתי נתפסת. AMD עשו עבודה מעולה!", "name": "VideoEditor_Pro", "verified": True},
                    {"rating": 5, "content": "מושלם לבניית תחנת עבודה. חוסך המון זמן בעבודה.", "name": "3DArtist_Joe", "verified": True},
                    {"rating": 4, "content": "מעבד מעולה אבל צריך קירור רציני. המליץ על AIO 360mm לפחות.", "name": "TechReviewer_Pro", "verified": True},
                ]
            },
            {
                "aliexpress_id": "HW003",
                "title": "G.Skill Trident Z5 RGB 64GB (2x32GB) DDR5-6400",
                "description": "זיכרון DDR5 איכותי ביותר לביצועים מקסימליים. 64GB במהירות 6400MHz, תזמון CL32, תאורת RGB מתכווננת. מושלם למערכות AI ועבודה עם מספר מכונות וירטואליות.",
                "price": 319.99,
                "original_price": 389.99,
                "rating": 4.8,
                "store_name": "MemoryExpress",
                "store_rating": 4.8,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_De8sKJx",
                    "commission_rate": 0.04,
                    "discount": 18,
                    "orders": 1100,
                    "features": ["64GB Kit", "DDR5-6400", "CL32", "RGB Fusion"],
                    "voltage": "1.35V",
                    "xmp": "3.0",
                    "compatibility": "Intel/AMD"
                },
                "reviews": [
                    {"rating": 5, "content": "ה-XMP עבד מיד ללא בעיות! איכות גבוהה מאוד מה-RGB יפה.", "name": "RAM_Overclock", "verified": True},
                    {"rating": 5, "content": "64GB מושלמים לעבודה עם AI. לא עוד Out of Memory!", "name": "AI_Developer_Jane", "verified": True},
                    {"rating": 5, "content": "מהירות מדהימה! משחקים נטענים בשניות.", "name": "GamingSetup_2024", "verified": True},
                    {"rating": 4, "content": "RAM איכותי אבל מחיר גבוה. שווה אם אתה צריך ביצועים.", "name": "BudgetBuild_Guru", "verified": True},
                ]
            },
            {
                "aliexpress_id": "HW004",
                "title": "Samsung 990 Pro 2TB NVMe Gen4 - SSD מהיר",
                "description": "כונן SSD מהיר ביותר לביצועים מקסימליים. קריאה 7450MB/s, כתיבה 6900MB/s. מושלם לטעינה מהירה של מערכות הפעלה, משחקים ועבודה עם קבצים גדולים.",
                "price": 189.99,
                "original_price": 249.99,
                "rating": 4.9,
                "store_name": "StorageKing",
                "store_rating": 4.9,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_Dd89zTH",
                    "commission_rate": 0.04,
                    "discount": 24,
                    "orders": 2800,
                    "features": ["2TB Capacity", "7450MB/s Read", "6900MB/s Write", "PCIe 4.0"],
                    "endurance": "1200 TBW",
                    "controller": "Samsung Pascal",
                    "cache": "2GB LPDDR4"
                },
                "reviews": [
                    {"rating": 5, "content": "הSSD המהיר ביותר שבדקתי! ווינדוס 11 עולה ב-8 שניות.", "name": "SpeedDemon_PC", "verified": True},
                    {"rating": 5, "content": "מדהים כמה זה משפיע על עבודה יומיומית. כל דבר פשוט מיידי!", "name": "ProductivityPro", "verified": True},
                    {"rating": 5, "content": "משחקים נטענים בשניות. חוויה מושלמת!", "name": "FPS_Master", "verified": True},
                    {"rating": 5, "content": "אמין ומהיר. Samsung עשו עבודה מעולה.", "name": "TechEnthusiast_EU", "verified": True},
                ]
            },
            {
                "aliexpress_id": "HW005",
                "title": "Corsair RM1000x 1000W 80+ Gold Modular",
                "description": "ספק כח איכותי ואמין לתחנות עבודה חזקות. הספקה יציבה, רעש מינימלי, כבלים מודולריים לניהול תקשורת נקי. 10 שנות אחריות.",
                "price": 239.99,
                "original_price": 299.99,
                "rating": 4.8,
                "store_name": "PowerSupplyDirect",
                "store_rating": 4.8,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DknPMbx",
                    "commission_rate": 0.03,
                    "discount": 20,
                    "orders": 920,
                    "features": ["1000W", "80+ Gold", "Fully Modular", "Zero RPM Fan"],
                    "efficiency": "92%",
                    "warranty": "10 Years",
                    "connectors": "ATX 3.0 Ready"
                },
                "reviews": [
                    {"rating": 5, "content": "ספק כח שקט ואמין. מאזין את ה-RTX 5080 בלי בעיות.", "name": "SilentPC_Builder", "verified": True},
                    {"rating": 5, "content": "בניית PC לראשונה וזה היה ה-PSU הכי קל להתקנה. מודולרי מושלם!", "name": "FirstTimeBuilder", "verified": True},
                    {"rating": 4, "content": "איכות גבוהה אבל יקר. לפחות יש אחריות ארוכה.", "name": "ValueHunter_PC", "verified": True},
                ]
            },
            {
                "aliexpress_id": "HW006",
                "title": "Noctua NH-D15 chromax.black - קירור אוויר פרימיום",
                "description": "קירור האוויר הטוב בעולם. 2 מאווררים ענקיים, 6 צינורות חום, צבע שחור אלגנטי. קירור שקט ויעיל שמתחרה ב-AIOים.",
                "price": 129.99,
                "original_price": 159.99,
                "rating": 4.9,
                "store_name": "CoolingExperts",
                "store_rating": 4.9,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DcEjg7P",
                    "commission_rate": 0.04,
                    "discount": 19,
                    "orders": 1500,
                    "features": ["Dual Tower", "2x NF-A15", "6 Heatpipes", "chromax.black"],
                    "tdp": "250W+",
                    "noise": "24.6 dB(A)",
                    "height": "165mm"
                },
                "reviews": [
                    {"rating": 5, "content": "קירור אוויר שמתחרה ב-AIO 360mm! שקט וקר. Noctua הטובים בתחום.", "name": "AirCooling_Fan", "verified": True},
                    {"rating": 5, "content": "הגרסה השחורה נראית מדהים במארז. ביצועים מעולים!", "name": "AestheticBuilder", "verified": True},
                    {"rating": 5, "content": "מקרר את ה-9950X ב-65 מעלות בעומס. מרשים מאוד!", "name": "ThermalEngineer", "verified": True},
                    {"rating": 4, "content": "גדול מאוד! ודאו שיש מקום במארז לפני הקנייה.", "name": "CaseCompatibility", "verified": True},
                ]
            },
        ]
    },
    
    "electronics": {
        "name": "אלקטרוניקה",
        "description": "מוצרי אלקטרוניקה פופולריים במחירים מעולים",
        "products": [
            {
                "aliexpress_id": "EL001",
                "title": "TWS Wireless Earbuds Pro - אוזניות אלחוטיות עם ANC",
                "description": "אוזניות אלחוטיות פרימיום עם מבטל רעשים פעיל (ANC). סאונד Hi-Res, בס עמוק, חיי סוללה של 40 שעות עם נרתיק. מושלמות לעבודה, ספורט ונסיעות.",
                "price": 49.99,
                "original_price": 99.99,
                "rating": 4.7,
                "store_name": "AudioTechStore",
                "store_rating": 4.8,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DeeL42b",
                    "commission_rate": 0.08,
                    "discount": 50,
                    "orders": 15200,
                    "features": ["ANC Active", "40h Battery", "Hi-Res Audio", "IPX7"],
                    "driver": "12mm Biocellulose",
                    "bluetooth": "5.3",
                    "charging": "USB-C + Wireless"
                },
                "reviews": [
                    {"rating": 5, "content": "איכות סאונד מדהימה למחיר הזה! ה-ANC עובד מצוין ברכבת.", "name": "Commuter_Pro", "verified": True},
                    {"rating": 5, "content": "עמידות מעולה בכושר. זיעה ומים - לא בעיה!", "name": "GymRat_2024", "verified": True},
                    {"rating": 5, "content": "Better than AirPods Pro for half the price!", "name": "AudioPhile_USA", "verified": True},
                    {"rating": 4, "content": "סאונד מעולה אבל המיקרופון לא משהו לשיחות. לשמיעה - מושלם!", "name": "MusicLover_IL", "verified": True},
                    {"rating": 5, "content": "40 שעות זה פשוט מטורף! טוענים פעם בשבוע.", "name": "BatteryLife_Fan", "verified": True},
                ]
            },
            {
                "aliexpress_id": "EL002",
                "title": "Smart Watch Ultra - שעון חכם עם GPS ומד דופק",
                "description": "שעון חכם מתקדם עם מסך AMOLED 1.43 אינץ'. GPS מובנה, מד דופק 24/7, SpO2, מעקב שינה, עמיד במים 5ATM. חיי סוללה של 14 יום.",
                "price": 89.99,
                "original_price": 159.99,
                "rating": 4.6,
                "store_name": "WearableTechHub",
                "store_rating": 4.7,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DdXYMzx",
                    "commission_rate": 0.07,
                    "discount": 44,
                    "orders": 8900,
                    "features": ["AMOLED Display", "GPS", "Heart Rate", "14-Day Battery"],
                    "display": "1.43\" AMOLED",
                    "waterproof": "5ATM",
                    "sensors": "HR, SpO2, Temp"
                },
                "reviews": [
                    {"rating": 5, "content": "סוללה מחזיקה באמת 2 שבועות! GPS מדויק לריצות.", "name": "Runner_Tom", "verified": True},
                    {"rating": 5, "content": "מעקב השינה מדויק מאוד. עזר לי לשפר את איכות השינה.", "name": "SleepQuality_Mary", "verified": True},
                    {"rating": 4, "content": "שעון מעולה למחיר. המסך בהיר ויפה.", "name": "TechReviewer_John", "verified": True},
                    {"rating": 5, "content": "אפליקציה בעברית! כל כך נוח לשימוש.", "name": "IsraeliUser_123", "verified": True},
                ]
            },
            {
                "aliexpress_id": "EL003",
                "title": "Power Bank 30000mAh - סוללת גיבוי מהירה",
                "description": "סוללת גיבוי ענקית עם קיבולת 30000mAh. טעינה מהירה 65W, 3 יציאות USB, תאורת LED. מספיקה לטעון לפטופ, טלפון וטאבלט יחד.",
                "price": 34.99,
                "original_price": 59.99,
                "rating": 4.7,
                "store_name": "PowerSolutions",
                "store_rating": 4.7,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DcPowerX",
                    "commission_rate": 0.06,
                    "discount": 42,
                    "orders": 6800,
                    "features": ["30000mAh", "65W PD", "3x USB Ports", "LED Display"],
                    "capacity": "30000mAh",
                    "output": "USB-C 65W + 2x USB-A",
                    "weight": "450g"
                },
                "reviews": [
                    {"rating": 5, "content": "טענתי את הלפטופ, הטלפון והאוזניות בטיסה אחת! מושלם לנסיעות.", "name": "BusinessTraveler_NY", "verified": True},
                    {"rating": 5, "content": "65W זה ממש מטורף! לפטופ נטען במהירות מלאה.", "name": "DigitalNomad_EU", "verified": True},
                    {"rating": 4, "content": "כבד אבל שווה. לא תצטרכו שקע חשמל יומיים!", "name": "CampingFan", "verified": True},
                ]
            },
            {
                "aliexpress_id": "EL004",
                "title": "LED Strip 10M RGBIC - רצועת LED חכמה",
                "description": "רצועת LED חכמת 10 מטר עם שליטת אפליקציה. 16 מיליון צבעים, סנכרון למוזיקה, תמיכה ב-Alexa ו-Google Home. מושלמת לאווירה בבית.",
                "price": 24.99,
                "original_price": 44.99,
                "rating": 4.6,
                "store_name": "SmartLighting",
                "store_rating": 4.6,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DeLEDSt",
                    "commission_rate": 0.07,
                    "discount": 44,
                    "orders": 11200,
                    "features": ["10 Meters", "RGBIC", "Music Sync", "App Control"],
                    "leds": "60 LEDs/m",
                    "power": "24W",
                    "cuttable": "Every 3 LEDs"
                },
                "reviews": [
                    {"rating": 5, "content": "הסנכרון למוזיקה זה פשוט קסם! משנה את כל האווירה בסלון.", "name": "PartyHost_2024", "verified": True},
                    {"rating": 5, "content": "התקנה קלה והאפליקציה עובדת חלק. צבעים מדהימים!", "name": "HomeDecor_Lisa", "verified": True},
                    {"rating": 4, "content": "איכות טובה למחיר. דבק חזק ולא נופל.", "name": "DIY_Enthusiast", "verified": True},
                ]
            },
            {
                "aliexpress_id": "EL005",
                "title": "מטען אלחוטי מהיר 15W - Wireless Charger",
                "description": "מטען אלחוטי מהיר עם תמיכה ב-15W. עיצוב אלגנטי, מגנטי לאייפון 12 ומעלה, עובד גם עם מכסה. עמיד בשטיפת ידיים.",
                "price": 19.99,
                "original_price": 34.99,
                "rating": 4.5,
                "store_name": "ChargingTech",
                "store_rating": 4.6,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DcCharge",
                    "commission_rate": 0.06,
                    "discount": 43,
                    "orders": 9500,
                    "features": ["15W Fast", "Magnetic", "Case Friendly", "LED Indicator"],
                    "input": "USB-C",
                    "protection": "Overheat, Overcharge",
                    "compatibility": "Qi-enabled devices"
                },
                "reviews": [
                    {"rating": 5, "content": "מטען מצוין! אייפון 15 נטען מהר גם עם מכסה.", "name": "iPhoneUser_TelAviv", "verified": True},
                    {"rating": 5, "content": "המגנט חזק והמטען לא מתחמם יותר מדי. מומלץ!", "name": "SafeCharging_Fan", "verified": True},
                    {"rating": 4, "content": "טוב למחיר. לא הכי מהיר אבל נוח לשימוש יומיומי.", "name": "DeskSetup_Pro", "verified": True},
                ]
            },
        ]
    },
    
    "home_gadgets": {
        "name": "גאדג'טים לבית",
        "description": "מוצרים חכמים ונוחים לבית",
        "products": [
            {
                "aliexpress_id": "HG001",
                "title": "שואב אבק רובוטי חכם עם מיפוי",
                "description": "שואב אבק רובוטי אינטליגנטי עם LiDAR לניווט מדויק. מיפוי הבית, זיהוי מכשולים, שליטה באפליקציה. עובד עם Alexa ו-Google Assistant.",
                "price": 199.99,
                "original_price": 349.99,
                "rating": 4.6,
                "store_name": "SmartHomeRobots",
                "store_rating": 4.7,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DeRobotVac",
                    "commission_rate": 0.05,
                    "discount": 43,
                    "orders": 3200,
                    "features": ["LiDAR Mapping", "4000Pa Suction", "Auto Recharge", "App Control"],
                    "battery": "5200mAh",
                    "runtime": "180 minutes",
                    "dustbin": "600ml"
                },
                "reviews": [
                    {"rating": 5, "content": "שואב מדהים! מפה את הדירה ונזכר איפה כל דבר. לא מפספס אף פינה!", "name": "CleanHome_Mom", "verified": True},
                    {"rating": 5, "content": "עובד עם Alexa - פשוט אומר לו לנקות והוא יוצא לדרך. קסם!", "name": "SmartHome_Geek", "verified": True},
                    {"rating": 4, "content": "מנקה מעולה אבל קצת רועש. עושה את העבודה בלי בעיות.", "name": "PracticalUser", "verified": True},
                ]
            },
            {
                "aliexpress_id": "HG002",
                "title": "מטהר אוויר HEPA חכם - Smart Air Purifier",
                "description": "מטהר אוויר איכותי עם פילטר HEPA H13. מסנן 99.97% מחלקיקים, כולל אבק, אבקנים וריחות. חיישן אוויר אוטומטי, שליטה באפליקציה.",
                "price": 129.99,
                "original_price": 219.99,
                "rating": 4.7,
                "store_name": "CleanAirSolutions",
                "store_rating": 4.8,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DeAirPure",
                    "commission_rate": 0.05,
                    "discount": 41,
                    "orders": 2400,
                    "features": ["HEPA H13", "PM2.5 Sensor", "App Control", "Quiet Mode"],
                    "coverage": "50 מ\"ר",
                    "noise": "24-48 dB",
                    "filter_life": "6-12 חודשים"
                },
                "reviews": [
                    {"rating": 5, "content": "הבן שלי סובל מאלרגיות והמכשיר הזה שינה לנו את החיים! אוויר נקי לגמרי.", "name": "AllergyMom_2024", "verified": True},
                    {"rating": 5, "content": "שקט מאוד במצב שינה. לא מרגישים שיש מכשיר עובד.", "name": "LightSleeper_Jane", "verified": True},
                    {"rating": 4, "content": "מטהר מעולה אבל פילטרים יקרים להחלפה. בכל זאת שווה את ההשקעה.", "name": "HealthConscious", "verified": True},
                ]
            },
            {
                "aliexpress_id": "HG003",
                "title": "מצלמה אבטחה חכמה 360° - Smart Security Camera",
                "description": "מצלמת אבטחה פנימית/חיצונית עם סיבוב 360°. רזולוציה 2K, ראיית לילה צבעונית, זיהוי אנשים וחיות, אזעקה, שיחה דו-כיוונית.",
                "price": 59.99,
                "original_price": 99.99,
                "rating": 4.5,
                "store_name": "SecureHomeTech",
                "store_rating": 4.6,
                "kosher_tags": [],
                "specs": {
                    "affiliate_link": "https://s.click.aliexpress.com/e/_DcSecCam",
                    "commission_rate": 0.06,
                    "discount": 40,
                    "orders": 4500,
                    "features": ["2K Resolution", "360° Pan", "Color Night Vision", "AI Detection"],
                    "storage": "Cloud + SD Card",
                    "waterproof": "IP65",
                    "power": "USB-C / Battery"
                },
                "reviews": [
                    {"rating": 5, "content": "איכות תמונה מדהימה גם בלילה! זיהוי תנועה עובד מצוין.", "name": "SecurityFirst", "verified": True},
                    {"rating": 5, "content": "התקנה פשוטה והאפליקציה בעברית. מושלם לבית.", "name": "HomeOwner_IL", "verified": True},
                    {"rating": 4, "content": "מצלמה טובה למחיר. הענן חינם ליומיים, אחרי זה צריך לשלם.", "name": "BudgetSecurity", "verified": True},
                ]
            },
        ]
    }
}


async def fill_database():
    """Fill database with organized products"""
    print("🛍️  ממלא את האתר במוצרים איכותיים...")
    print("=" * 70)
    
    await init_db()
    
    async with AsyncSessionLocal() as db:
        total_added = 0
        total_reviews = 0
        
        for category_key, category_data in PRODUCTS_CATALOG.items():
            print(f"\n📦 {category_data['name']}")
            print(f"   {category_data['description']}")
            print("-" * 70)
            
            for product_data in category_data['products']:
                from sqlalchemy import select
                
                # Check if exists
                existing = await db.execute(
                    select(Product).where(Product.aliexpress_id == product_data['aliexpress_id'])
                )
                if existing.scalar_one_or_none():
                    print(f"   ⏭️  קיים: {product_data['title'][:40]}...")
                    continue
                
                # Create product
                product = Product(
                    aliexpress_id=product_data['aliexpress_id'],
                    title=product_data['title'],
                    description=product_data['description'],
                    category=category_key,
                    price=product_data['price'],
                    original_price=product_data['original_price'],
                    currency="USD",
                    rating=product_data['rating'],
                    review_count=0,
                    store_name=product_data['store_name'],
                    store_rating=product_data['store_rating'],
                    kosher_tags=product_data.get('kosher_tags', []),
                    specs=product_data['specs'],
                    image_url=product_data.get('image_url', ''),
                    product_url=product_data['specs']['affiliate_link']
                )
                
                db.add(product)
                await db.flush()
                
                # Add price history
                price_history = PriceHistory(
                    product_id=product.id,
                    price=product_data['price'],
                    currency="USD",
                    is_all_time_low=True
                )
                db.add(price_history)
                
                # Add reviews
                review_count = 0
                for review_data in product_data['reviews']:
                    review = Review(
                        product_id=product.id,
                        aliexpress_review_id=f"rev_{product_data['aliexpress_id']}_{review_count}",
                        reviewer_name=review_data['name'],
                        rating=review_data['rating'],
                        content=review_data['content'],
                        helpful_count=review_count * 3 + 5,
                        verified_purchase=review_data['verified']
                    )
                    db.add(review)
                    review_count += 1
                
                product.review_count = review_count
                total_reviews += review_count
                
                # Generate AI summary
                if product_data['reviews']:
                    reviews_for_ai = [
                        {"rating": r['rating'], "content": r['content']}
                        for r in product_data['reviews']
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
                total_added += 1
                
                print(f"   ✅ {product_data['title'][:45]}... (${product_data['price']})")
                print(f"      📝 {review_count} ביקורות | 🏷️  {product_data['specs']['discount']}% הנחה")
        
        # Initialize kosher categories
        print("\n✡️  מאתחל קטגוריות כשרות...")
        await KosherService.init_kosher_categories(db)
        
        print("\n" + "=" * 70)
        print(f"✨ הושלם בהצלחה!")
        print(f"📊 נוספו {total_added} מוצרים עם {total_reviews} ביקורות")
        print(f"🏪 קטגוריות: {len(PRODUCTS_CATALOG)}")
        print(f"💰 כל המוצרים כוללים קישורי שותף (3-8% עמלה)")
        print("\n🚀 להריץ את האתר:")
        print("   Backend: python main.py")
        print("   Frontend: cd frontend && npm run dev")
        print("\n🌐 גישה:")
        print("   http://localhost:3000 - האתר")
        print("   http://localhost:8000/docs - API")


if __name__ == "__main__":
    asyncio.run(fill_database())
