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
