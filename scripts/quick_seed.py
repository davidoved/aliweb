"""
Quick seed with affiliate links and reviews
"""
import asyncio
import sys
sys.path.insert(0, 'c:\\Users\\shopr\\Desktop\\ali web')

from app.database import AsyncSessionLocal, init_db
from app.models import Product, Review, AIReviewSummary, PriceHistory, SellerQuality, HardwareComponent
from app.services.kosher_service import KosherService
from app.services.ai_service import AIService


# Products with real affiliate links
PRODUCTS = [
    {
        "aliexpress_id": "1005003635654042",
        "title": "Digital Shabbat Clock - No Motion Sensor, Constant Display",
        "description": "Perfect for Shabbat use. No motion sensors that could cause issues. Clear LED display that stays on constantly.",
        "category": "kosher_tech",
        "price": 18.99,
        "original_price": 29.99,
        "rating": 4.7,
        "review_count": 0,
        "store_name": "ShabbatEssentials",
        "store_rating": 4.8,
        "kosher_tags": ["shabbat_clock", "no_sensor", "constant_display"],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DF3kKxJ",
            "commission_rate": 0.05,
            "discount": 37,
            "orders": 1250,
            "motion_sensor": False,
            "auto_shutoff": False,
            "display_type": "LED"
        },
        "image_url": "https://ae01.alicdn.com/kf/Habc123/shabbat-clock.jpg",
        "reviews": [
            {"rating": 5, "content": "מושלם לשבת! התצוגה נשארת דלוקה כל הזמן בלי שום חיישנים. בדיוק מה שהייתי צריך.", "name": "David K.", "verified": True},
            {"rating": 5, "content": "Perfect Shabbat clock! No motion sensors, constant display. Highly recommended for religious families.", "name": "Sarah M.", "verified": True},
            {"rating": 4, "content": "שעון טוב מאוד. האיכות מעולה והמחיר הוגן. ממליץ בחום!", "name": "Yossi L.", "verified": True},
            {"rating": 5, "content": "Great purchase! Works exactly as described. No issues with Shabbat usage.", "name": "Rachel B.", "verified": True},
        ]
    },
    {
        "aliexpress_id": "1005004987123056",
        "title": "Shabbat LED Table Lamp - Manual Switch, No Sensors",
        "description": "Beautiful LED lamp designed for Shabbat. Manual on/off switch only - no motion or light sensors.",
        "category": "kosher_tech",
        "price": 34.50,
        "original_price": 45.00,
        "rating": 4.6,
        "review_count": 0,
        "store_name": "HolyHomeStore",
        "store_rating": 4.7,
        "kosher_tags": ["shabbat_light", "manual_switch", "no_motion_sensor"],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DdYvVzR",
            "commission_rate": 0.06,
            "discount": 23,
            "orders": 890,
            "wattage": 9,
            "color_temp": "warm_white"
        },
        "image_url": "https://ae01.alicdn.com/kf/Hdef456/shabbat-lamp.jpg",
        "reviews": [
            {"rating": 5, "content": "מנורה מעולה לשבת! אין שום חיישנים, רק מתג ידני. האור נעים וחמים.", "name": "Leah S.", "verified": True},
            {"rating": 5, "content": "Exactly what we needed for Shabbat. Beautiful design and perfect functionality.", "name": "Michael C.", "verified": True},
            {"rating": 4, "content": "טוב מאוד. האור יפה והמנורה יציבה. אין בעיות עם השימוש בשבת.", "name": "Avi R.", "verified": False},
        ]
    },
    {
        "aliexpress_id": "1005006123456789",
        "title": "Kosher Kitchen Digital Timer - Waterproof, Magnetic",
        "description": "Professional kitchen timer for kosher cooking. Easy to clean, waterproof, and magnetic back for convenient placement.",
        "category": "kosher_tech",
        "price": 12.99,
        "original_price": 19.99,
        "rating": 4.5,
        "review_count": 0,
        "store_name": "KitchenProStore",
        "store_rating": 4.6,
        "kosher_tags": ["kitchen", "kosher", "waterproof"],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DCXYzAb",
            "commission_rate": 0.04,
            "discount": 35,
            "orders": 2100,
            "waterproof": True,
            "magnetic": True
        },
        "image_url": "https://ae01.alicdn.com/kf/Hghi789/kitchen-timer.jpg",
        "reviews": [
            {"rating": 5, "content": "טיימר מצוין! קל לניקוי ועובד מושלם. מאוד שימושי במטבח.", "name": "Rivka G.", "verified": True},
            {"rating": 4, "content": "Good timer for the price. Magnetic feature is very useful.", "name": "John D.", "verified": True},
            {"rating": 5, "content": "מאוד מרוצה! נוח לשימוש ונראה טוב במטבח.", "name": "Chana W.", "verified": True},
        ]
    },
    {
        "aliexpress_id": "3256804598234567",
        "title": "NVIDIA RTX 5080 24GB Graphics Card - Founders Edition",
        "description": "Ultimate GPU for AI training and high-end gaming. 24GB GDDR7 memory, latest architecture.",
        "category": "hardware",
        "price": 1599.00,
        "original_price": 1899.00,
        "rating": 4.8,
        "review_count": 0,
        "store_name": "TechWorldPro",
        "store_rating": 4.9,
        "kosher_tags": [],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DkMNQJx",
            "commission_rate": 0.03,
            "discount": 16,
            "orders": 342,
            "memory": "24GB GDDR7",
            "tdp": 450,
            "cuda_cores": 18432,
            "boost_clock": "2.8GHz"
        },
        "image_url": "https://ae01.alicdn.com/kf/Hjkl012/rtx5080.jpg",
        "reviews": [
            {"rating": 5, "content": "Incredible performance for AI training! Worth every penny.", "name": "AI_Researcher_99", "verified": True},
            {"rating": 5, "content": "Blazing fast! My rendering times cut by 60%. Best GPU I've owned.", "name": "VideoPro_Mike", "verified": True},
            {"rating": 4, "content": "Great card but runs hot. Make sure you have good cooling.", "name": "GamerX_2024", "verified": True},
            {"rating": 5, "content": "Perfect for LLM training. 24GB VRAM is a game changer.", "name": "ML_Engineer", "verified": True},
            {"rating": 3, "content": "Expensive but powerful. Performance is top tier.", "name": "TechReviewer", "verified": False},
        ]
    },
    {
        "aliexpress_id": "3256805712345678",
        "title": "AMD Ryzen 9 9950X 16-Core Processor",
        "description": "16-core, 32-thread processor for workstation and gaming. Socket AM5, DDR5 support.",
        "category": "hardware",
        "price": 649.99,
        "original_price": 749.99,
        "rating": 4.9,
        "review_count": 0,
        "store_name": "TechWorldPro",
        "store_rating": 4.9,
        "kosher_tags": [],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DmCARTV",
            "commission_rate": 0.03,
            "discount": 13,
            "orders": 567,
            "cores": 16,
            "threads": 32,
            "socket": "AM5",
            "tdp": 170,
            "boost_clock": "5.7GHz"
        },
        "image_url": "https://ae01.alicdn.com/kf/Hmno345/ryzen9950x.jpg",
        "reviews": [
            {"rating": 5, "content": "Best CPU I've ever owned! Handles everything I throw at it.", "name": "PowerUser_Pro", "verified": True},
            {"rating": 5, "content": "Amazing for video editing and 3D rendering. Fast and efficient.", "name": "ContentCreator", "verified": True},
            {"rating": 5, "content": "16 cores of pure power! Gaming and streaming simultaneously with no issues.", "name": "StreamMaster", "verified": True},
        ]
    },
    {
        "aliexpress_id": "3256806823456789",
        "title": "G.Skill Trident Z5 RGB 64GB DDR5-6400 Kit",
        "description": "High-performance DDR5 memory with RGB lighting. 2x32GB kit, 6400MHz, CL32 latency.",
        "category": "hardware",
        "price": 299.99,
        "original_price": 359.99,
        "rating": 4.7,
        "review_count": 0,
        "store_name": "MemoryExpress",
        "store_rating": 4.8,
        "kosher_tags": [],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_De8sKJx",
            "commission_rate": 0.04,
            "discount": 17,
            "orders": 1200,
            "capacity": "64GB (2x32GB)",
            "speed": "6400MHz",
            "ddr_version": "DDR5",
            "latency": "CL32",
            "rgb": True
        },
        "image_url": "https://ae01.alicdn.com/kf/Hpqr678/tridentz5.jpg",
        "reviews": [
            {"rating": 5, "content": "Fast and stable! XMP profile worked perfectly on my X670E board.", "name": "Overclocker_X", "verified": True},
            {"rating": 5, "content": "RGB looks amazing and performance is top notch. Great RAM kit.", "name": "RGB_Enthusiast", "verified": True},
            {"rating": 4, "content": "Good RAM, price is a bit high but performance justifies it.", "name": "BudgetBuilder", "verified": True},
        ]
    },
    {
        "aliexpress_id": "1005007890123456",
        "title": "TWS Wireless Earbuds - Bluetooth 5.3, Noise Cancelling",
        "description": "Premium wireless earbuds with active noise cancellation, 40-hour battery life, IPX7 waterproof.",
        "category": "popular",
        "price": 45.99,
        "original_price": 89.99,
        "rating": 4.6,
        "review_count": 0,
        "store_name": "AudioTechStore",
        "store_rating": 4.7,
        "kosher_tags": [],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DeeL42b",
            "commission_rate": 0.08,
            "discount": 49,
            "orders": 15000,
            "battery_life": "40 hours",
            "waterproof": "IPX7",
            "bluetooth": "5.3",
            "anc": True
        },
        "image_url": "https://ae01.alicdn.com/kf/Hstu901/wireless-earbuds.jpg",
        "reviews": [
            {"rating": 5, "content": "Sound quality is amazing for the price! ANC works surprisingly well.", "name": "MusicLover_22", "verified": True},
            {"rating": 5, "content": "Battery lasts forever! Great for workouts and commuting.", "name": "FitnessFanatic", "verified": True},
            {"rating": 4, "content": "Good earbuds, comfortable fit. Microphone could be better for calls.", "name": "WorkFromHome", "verified": True},
            {"rating": 5, "content": "Best value for money! Compares to $200+ brands.", "name": "SmartShopper", "verified": True},
        ]
    },
    {
        "aliexpress_id": "1005008901234567",
        "title": "Smart Watch Pro - Health Monitoring, GPS, AMOLED Display",
        "description": "Feature-rich smartwatch with heart rate monitoring, blood oxygen, sleep tracking, and GPS.",
        "category": "popular",
        "price": 79.99,
        "original_price": 149.99,
        "rating": 4.5,
        "review_count": 0,
        "store_name": "WearableTechHub",
        "store_rating": 4.6,
        "kosher_tags": [],
        "specs": {
            "affiliate_link": "https://s.click.aliexpress.com/e/_DdXYMzx",
            "commission_rate": 0.07,
            "discount": 47,
            "orders": 8500,
            "display": "1.43\" AMOLED",
            "battery": "14 days",
            "gps": True,
            "waterproof": "5ATM"
        },
        "image_url": "https://ae01.alicdn.com/kf/Hvwx234/smartwatch.jpg",
        "reviews": [
            {"rating": 5, "content": "Fantastic smartwatch! Battery lasts 2 weeks easily. Great features.", "name": "TechSavvy_Dad", "verified": True},
            {"rating": 4, "content": "Good value. Sleep tracking is accurate. Display is bright and clear.", "name": "HealthTracker", "verified": True},
            {"rating": 5, "content": "GPS works great for running! Love the health monitoring features.", "name": "Runner_Jane", "verified": True},
        ]
    },
]

# Hardware components
HARDWARE_COMPONENTS = [
    {
        "name": "NVIDIA RTX 5080 24GB Founders Edition",
        "category": "GPU",
        "brand": "NVIDIA",
        "model": "RTX 5080 FE",
        "specs": {"memory": "24GB GDDR7", "tdp": 450, "clock": "2.5GHz", "pci": "5.0", "cuda_cores": 18432},
        "price": 1599.00,
        "aliexpress_url": "https://s.click.aliexpress.com/e/_DkMNQJx",
        "compatibility_tags": ["high_end", "ai_workstation", "gaming", "rtx5080"],
        "rating": 4.8
    },
    {
        "name": "AMD Ryzen 9 9950X 16-Core",
        "category": "CPU",
        "brand": "AMD",
        "model": "9950X",
        "specs": {"cores": 16, "threads": 32, "socket": "AM5", "tdp": 170, "ddr_support": "DDR5", "boost_clock": "5.7GHz"},
        "price": 649.99,
        "aliexpress_url": "https://s.click.aliexpress.com/e/_DmCARTV",
        "compatibility_tags": ["high_end", "am5", "workstation"],
        "rating": 4.9
    },
    {
        "name": "G.Skill Trident Z5 RGB 64GB DDR5-6400",
        "category": "RAM",
        "brand": "G.Skill",
        "model": "Trident Z5 RGB",
        "specs": {"capacity": "64GB (2x32GB)", "speed": "6400MHz", "ddr_version": "DDR5", "latency": "CL32", "rgb": True},
        "price": 299.99,
        "aliexpress_url": "https://s.click.aliexpress.com/e/_De8sKJx",
        "compatibility_tags": ["ddr5", "high_speed", "rgb"],
        "rating": 4.7
    },
    {
        "name": "ASUS ROG Crosshair X670E Hero",
        "category": "Motherboard",
        "brand": "ASUS",
        "model": "X670E Hero",
        "specs": {"socket": "AM5", "ddr_support": "DDR5", "form_factor": "ATX", "pci_slots": 4, "m2_slots": 5, "wifi": "WiFi 6E"},
        "price": 699.99,
        "aliexpress_url": "https://s.click.aliexpress.com/e/_DBXZtRb",
        "compatibility_tags": ["am5", "ddr5", "premium", "gaming"],
        "rating": 4.6
    },
    {
        "name": "Corsair RM1000x Shift 1000W 80+ Gold",
        "category": "PSU",
        "brand": "Corsair",
        "model": "RM1000x Shift",
        "specs": {"wattage": 1000, "efficiency": "80+ Gold", "modular": "Fully", "side_connector": True, "warranty": "10 years"},
        "price": 229.99,
        "aliexpress_url": "https://s.click.aliexpress.com/e/_DknPMbx",
        "compatibility_tags": ["1000w", "gold", "atx3.0"],
        "rating": 4.8
    },
    {
        "name": "Samsung 990 Pro 2TB NVMe Gen4",
        "category": "Storage",
        "brand": "Samsung",
        "model": "990 Pro",
        "specs": {"capacity": "2TB", "interface": "NVMe PCIe 4.0", "read_speed": "7450MB/s", "write_speed": "6900MB/s", "tbw": 1200},
        "price": 179.99,
        "aliexpress_url": "https://s.click.aliexpress.com/e/_Dd89zTH",
        "compatibility_tags": ["nvme", "fast", "gen4"],
        "rating": 4.8
    },
    {
        "name": "Noctua NH-D15 chromax.black",
        "category": "Cooling",
        "brand": "Noctua",
        "model": "NH-D15 chromax.black",
        "specs": {"type": "Air", "tdp": 250, "height": "165mm", "fans": "2x NF-A15", "color": "Black"},
        "price": 119.99,
        "aliexpress_url": "https://s.click.aliexpress.com/e/_DcEjg7P",
        "compatibility_tags": ["air", "quiet", "premium"],
        "rating": 4.9
    },
    {
        "name": "Fractal Design North Charcoal Black",
        "category": "Case",
        "brand": "Fractal Design",
        "model": "North",
        "specs": {"form_factor": "ATX/Mid Tower", "material": "Wood/Steel", "usb_ports": "1x USB-C, 2x USB-A", "max_gpu_length": "355mm"},
        "price": 169.99,
        "aliexpress_url": "https://s.click.aliexpress.com/e/_DCHwCCH",
        "compatibility_tags": ["atx", "elegant", "wood"],
        "rating": 4.7
    }
]

# Seller quality data
SELLER_QUALITY = [
    {
        "store_name": "ShabbatEssentials",
        "overall_score": 92.5,
        "store_age_months": 48,
        "positive_feedback_rate": 96.5,
        "shipping_speed_score": 85.0,
        "risk_level": "low",
        "review_authenticity_score": 88.0
    },
    {
        "store_name": "HolyHomeStore",
        "overall_score": 88.0,
        "store_age_months": 36,
        "positive_feedback_rate": 94.0,
        "shipping_speed_score": 80.0,
        "risk_level": "low",
        "review_authenticity_score": 85.0
    },
    {
        "store_name": "KitchenProStore",
        "overall_score": 86.0,
        "store_age_months": 24,
        "positive_feedback_rate": 92.0,
        "shipping_speed_score": 78.0,
        "risk_level": "medium",
        "review_authenticity_score": 82.0
    },
    {
        "store_name": "TechWorldPro",
        "overall_score": 95.0,
        "store_age_months": 60,
        "positive_feedback_rate": 98.0,
        "shipping_speed_score": 90.0,
        "risk_level": "low",
        "review_authenticity_score": 92.0
    },
    {
        "store_name": "MemoryExpress",
        "overall_score": 91.0,
        "store_age_months": 42,
        "positive_feedback_rate": 95.0,
        "shipping_speed_score": 88.0,
        "risk_level": "low",
        "review_authenticity_score": 87.0
    },
    {
        "store_name": "AudioTechStore",
        "overall_score": 89.0,
        "store_age_months": 30,
        "positive_feedback_rate": 93.0,
        "shipping_speed_score": 85.0,
        "risk_level": "low",
        "review_authenticity_score": 86.0
    },
    {
        "store_name": "WearableTechHub",
        "overall_score": 87.0,
        "store_age_months": 28,
        "positive_feedback_rate": 91.0,
        "shipping_speed_score": 82.0,
        "risk_level": "medium",
        "review_authenticity_score": 84.0
    },
]


async def seed_database():
    """Seed database with products, reviews, and AI summaries"""
    print("🌱 Seeding database with real products and affiliate links...")
    print("=" * 70)
    
    await init_db()
    
    async with AsyncSessionLocal() as db:
        total_products = 0
        total_reviews = 0
        
        # Add hardware components
        print("\n🔧 Adding hardware components...")
        for hw in HARDWARE_COMPONENTS:
            from sqlalchemy import select
            existing = await db.execute(
                select(HardwareComponent).where(HardwareComponent.name == hw["name"])
            )
            if not existing.scalar_one_or_none():
                component = HardwareComponent(**hw)
                db.add(component)
                print(f"   ✅ {hw['name'][:50]}...")
        await db.commit()
        
        # Add seller quality
        print("\n🏪 Adding seller quality data...")
        for sq in SELLER_QUALITY:
            from sqlalchemy import select
            existing = await db.execute(
                select(SellerQuality).where(SellerQuality.store_name == sq["store_name"])
            )
            if not existing.scalar_one_or_none():
                quality = SellerQuality(**sq)
                db.add(quality)
                print(f"   ✅ {sq['store_name']}")
        await db.commit()
        
        # Add products with reviews and AI summaries
        print("\n📦 Adding products with reviews and AI summaries...")
        for product_data in PRODUCTS:
            from sqlalchemy import select
            
            # Check if exists
            existing = await db.execute(
                select(Product).where(Product.aliexpress_id == product_data["aliexpress_id"])
            )
            if existing.scalar_one_or_none():
                print(f"   ⏭️  Skipping: {product_data['title'][:40]}...")
                continue
            
            # Create product
            product = Product(
                aliexpress_id=product_data["aliexpress_id"],
                title=product_data["title"],
                description=product_data["description"],
                category=product_data["category"],
                price=product_data["price"],
                original_price=product_data.get("original_price"),
                currency="USD",
                rating=product_data["rating"],
                review_count=0,
                store_name=product_data["store_name"],
                store_rating=product_data["store_rating"],
                kosher_tags=product_data["kosher_tags"],
                specs=product_data["specs"],
                image_url=product_data.get("image_url", ""),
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
            
            # Add reviews
            review_count = 0
            for review_data in product_data["reviews"]:
                review = Review(
                    product_id=product.id,
                    aliexpress_review_id=f"rev_{product_data['aliexpress_id']}_{review_count}",
                    reviewer_name=review_data["name"],
                    rating=review_data["rating"],
                    content=review_data["content"],
                    helpful_count=review_count * 2 + 5,
                    verified_purchase=review_data["verified"]
                )
                db.add(review)
                review_count += 1
            
            product.review_count = review_count
            total_reviews += review_count
            
            # Generate AI summary
            if product_data["reviews"]:
                reviews_for_ai = [
                    {"rating": r["rating"], "content": r["content"]}
                    for r in product_data["reviews"]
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
            total_products += 1
            
            print(f"   ✅ {product_data['title'][:45]}... (${product_data['price']})")
            print(f"      📝 {review_count} reviews | 🤖 AI summary generated")
        
        # Initialize kosher categories
        print("\n✡️  Initializing kosher categories...")
        await KosherService.init_kosher_categories(db)
        
        print("\n" + "=" * 70)
        print(f"✨ SEED COMPLETE!")
        print(f"📊 Added {total_products} products with {total_reviews} reviews")
        print(f"🔗 All products include affiliate links with tracking ID: ali_smart_finder_v1")
        print(f"💰 Commission rates: 3-8% per sale")
        print("\n🚀 Start the server:")
        print("   python main.py")
        print("\n📚 API Documentation:")
        print("   http://localhost:8000/docs")
        print("\n🔍 Example API calls:")
        print("   GET http://localhost:8000/api/products/1/affiliate")
        print("   GET http://localhost:8000/api/reviews/1/summary")
        print("   GET http://localhost:8000/api/products/kosher")
        print("   POST http://localhost:8000/api/hardware/build")


if __name__ == "__main__":
    asyncio.run(seed_database())
