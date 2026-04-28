# AliExpress Smart Shopping Platform

פלטפורמת קניות חכמה מבוססת AliExpress עם 5 פיצ'רים מרכזיים:

## 🚀 התכונות העיקריות

### 1. AI-Powered Review Aggregator
- סיכום אוטומטי של ביקורות: 3 סיבות לקנות, 3 סיבות לוותר
- ניתוח סנטימנט בזמן אמת
- זיהוי ביקורות מזויפות (בוטים)

**API Endpoint:** `GET /api/reviews/{product_id}/summary`

### 2. Niche Curation: "The Kosher Tech"
- קטגוריות מותאמות לקהל דתי/חרדי:
  - שעוני שבת דיגיטליים
  - מנורות שבת ללא חיישנים
  - גאדג'טים למטבח כשר
  - טלפונים כשרים

**API Endpoint:** `GET /api/products/kosher`

### 3. Smart Hardware Configurator
- בונה תחנות עבודה ל-AI, גיימינג, ומשרד
- בדיקת תאימות רכיבים אוטומטית
- התאמה לתקציב

**API Endpoint:** `POST /api/hardware/build`

### 4. Real-Time Price Tracking
- מעקב היסטוריית מחירים
- התראות על "מחיר הנמוך ביותר אי פעם"
- גרפים וסטטיסטיקות

**API Endpoint:** `GET /api/price-tracking/{product_id}/statistics`

### 5. Quality Inspection Benchmarks
- ציון אמינות מוכר (0-100)
- זיהוי ביקורות אמיתיות vs בוטים
- המלצות קנייה מבוססות נתונים

**API Endpoint:** `GET /api/quality/products/{product_id}/score`

### 6. 🆕 Advanced Hardware Configurator (The Precision Configurator)
- בניית תחנות עבודה מדויקות לפי מטרה (AI Training, Gaming 4K, etc.)
- חלוקת תקציב חכמה לפי קטגוריה
- בדיקת תאימות אוטומטית בין רכיבים
- ציון ביצועים מותאם למטרה

**API Endpoints:**
- `GET /api/workstation/purposes` - רשימת מטרות זמינות
- `POST /api/workstation/build-workstation` - בניית תחנה

### 7. 🆕 Lifestyle Curator (The Kosher Tech & Home Hub)
- תו תקן "כשר" עם 2 רמות: קפדני ורגיל
- בדיקות אימות אוטומטיות (חיישנים, כיבוי אוטומטי)
- ציון אמון (Trust Score) לכל מוצר
- אוספים מאושרים לפי קטגוריות

**API Endpoints:**
- `GET /api/lifestyle/categories` - קטגוריות Lifestyle
- `GET /api/lifestyle/curated/kosher_tech` - מוצרים כשרים מאושרים
- `GET /api/lifestyle/verify/{product_id}` - אימות מוצר ספציפי

### 8. 🆕 Value Analyzer (Deal Hunter & Review Summarizer)
- ניתוח היסטוריית מחירים (90 ימים)
- זיהוי "מחיר היסטורי" ומגמות
- זיהוי ביקורות מזויפות/בוטים
- ציון אותנטיות ביקורות
- המלצת קניה חכמה

**API Endpoints:**
- `GET /api/value/{product_id}/price-history` - ניתוח מחיר מפורט
- `GET /api/value/{product_id}/review-quality` - איכות ביקורות
- `GET /api/value/{product_id}/full-analysis` - ניתוח ערך מלא
- `GET /api/value/compare?product_ids=1,2,3` - השוואת מוצרים
- `GET /api/value/deals/today` - מבצעי היום

## 📦 מוצרים במערכת

### קטגוריות מרכזיות:
1. **✡️ טכנולוגיה כשרה (6 מוצרים)**
   - שעוני שבת דיגיטליים
   - מנורות שבת LED
   - טיימרים למטבח
   - מנורות לילה
   - מצלמות אבטחה כשרות

2. **🖥️ חומרה ומחשבים (6 מוצרים)**
   - NVIDIA RTX 5080
   - AMD Ryzen 9 9950X
   - זיכרון DDR5 RGB
   - SSD NVMe Gen4
   - ספקי כח מודולריים
   - קירורי אוויר Noctua

3. **📱 אלקטרוניקה (5+ מוצרים)**
   - אוזניות אלחוטיות TWS Pro
   - שעונים חכמים
   - סוללות גיבוי
   - רצועות LED
   - מטענים אלחוטיים
   - דיסקים קשיחים SSD
   - מצלמות דיגיטליות

4. **🏠 גאדג'טים לבית (3+ מוצרים)**
   - שואבי אבק רובוטיים
   - מטהרי אוויר HEPA
   - מצלמות אבטחה
   - מצלמות WiFi חכמות

**סה"כ: 23+ מוצרים** עם תיאורים מפורטים (1000+ מילים למוצר)

## 🛠️ התקנה והרצה

### דרישות
- Python 3.9+
- SQLite (או PostgreSQL ל-production)

### התקנה
```bash
# התקנת תלויות
pip install -r requirements.txt

# הגדרת משתני סביבה
cp .env.example .env
# ערוך את קובץ .env והוסף את מפתח ה-OpenAI שלך

# הרצת השרת
python main.py
```

### הרצה עם Docker
```bash
docker build -t aliexpress-smart .
docker run -p 8000:8000 aliexpress-smart
```

## 📚 תיעוד API

לאחר ההרצה, הדוקומנטציה זמינה ב:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🗄️ מבנה בסיס הנתונים

```
products              - מוצרים
reviews               - ביקורות
ai_review_summaries   - סיכומי AI
price_history         - היסטוריית מחירים
price_alerts          - התראות מחיר
hardware_components   - רכיבי חומרה
hardware_builds       - הרכבות מחשבים
seller_quality        - איכות מוכרים
kosher_categories     - קטגוריות כשרות
```

## 🔧 פיתוח

### הרצת בדיקות
```bash
pytest
```

### אתחול נתונים לדוגמה
```bash
python scripts/seed_data.py
```

## 📝 רישיון
MIT License
