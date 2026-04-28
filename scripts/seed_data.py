"""
Seed script to populate the database with sample data
"""
import asyncio
import sys
sys.path.insert(0, 'c:\\Users\\shopr\\Desktop\\ali web')

from sqlalchemy.ext.asyncio import AsyncSession
from app.database import AsyncSessionLocal, init_db
from app.models import (
    Product, Review, HardwareComponent, 
    KosherCategory, SellerQuality
)
from app.services.kosher_service import KosherService


async def seed_products(db: AsyncSession):
    """Add sample products"""
    products = [
        Product(
            aliexpress_id="123456789",
            title="Digital Shabbat Clock - No Motion Sensor",
            description="Perfect digital clock for Shabbat use. No motion sensors, constant display.",
            category="Home & Garden",
            subcategory="Clocks",
            price=25.99,
            rating=4.5,
            review_count=234,
            store_name="ShabbatStore",
            store_rating=4.8,
            kosher_tags=["shabbat_clock", "no_sensor"],
            specs={"display": "LCD", "battery": "AA", "motion_sensor": False},
            product_url="https://aliexpress.com/item/123456789.html"
        ),
        Product(
            aliexpress_id="987654321",
            title="Kosher Kitchen Digital Timer",
            description="Digital timer for kitchen use, easy to clean, suitable for kosher kitchens",
            category="Home & Garden",
            subcategory="Kitchen",
            price=12.50,
            rating=4.3,
            review_count=156,
            store_name="KosherGadgets",
            store_rating=4.6,
            kosher_tags=["kitchen", "kosher"],
            specs={"waterproof": True, "magnetic": True},
            product_url="https://aliexpress.com/item/987654321.html"
        ),
        Product(
            aliexpress_id="456789123",
            title="Shabbat LED Lamp - Manual Switch Only",
            description="LED lamp perfect for Shabbat. No motion or light sensors. Manual on/off only.",
            category="Lights & Lighting",
            subcategory="Table Lamps",
            price=34.99,
            rating=4.7,
            review_count=89,
            store_name="ShabbatStore",
            store_rating=4.8,
            kosher_tags=["shabbat_light", "manual_switch"],
            specs={"motion_sensor": False, "light_sensor": False, "wattage": 9},
            product_url="https://aliexpress.com/item/456789123.html"
        ),
        Product(
            aliexpress_id="789123456",
            title="NVIDIA RTX 5080 Graphics Card",
            description="High-end GPU for AI workstations and gaming",
            category="Computer & Office",
            subcategory="Graphics Cards",
            price=1299.99,
            rating=4.6,
            review_count=452,
            store_name="TechWholesale",
            store_rating=4.5,
            kosher_tags=[],
            specs={"memory": "24GB GDDR7", "tdp": 450, "pci": "5.0"},
            product_url="https://aliexpress.com/item/789123456.html"
        ),
        Product(
            aliexpress_id="321654987",
            title="AMD Ryzen 9 9950X CPU",
            description="16-core processor for high-performance computing",
            category="Computer & Office",
            subcategory="CPUs",
            price=649.99,
            rating=4.8,
            review_count=328,
            store_name="TechWholesale",
            store_rating=4.5,
            kosher_tags=[],
            specs={"cores": 16, "threads": 32, "socket": "AM5", "tdp": 170},
            product_url="https://aliexpress.com/item/321654987.html"
        ),
    ]
    
    for product in products:
        db.add(product)
    
    await db.commit()
    print(f"✅ Added {len(products)} products")


async def seed_reviews(db: AsyncSession):
    """Add sample reviews"""
    reviews = [
        Review(
            product_id=1,
            aliexpress_review_id="rev_001",
            reviewer_name="David Cohen",
            rating=5,
            content="Perfect for Shabbat! No issues with the display. Works exactly as described.",
            helpful_count=12,
            verified_purchase=True
        ),
        Review(
            product_id=1,
            aliexpress_review_id="rev_002",
            reviewer_name="Sarah Levy",
            rating=5,
            content="Great clock, very clear display. Perfect for our family.",
            helpful_count=8,
            verified_purchase=True
        ),
        Review(
            product_id=1,
            aliexpress_review_id="rev_003",
            reviewer_name="Michael",
            rating=4,
            content="Good product but packaging could be better. Clock works great though.",
            helpful_count=3,
            verified_purchase=True
        ),
        Review(
            product_id=4,
            aliexpress_review_id="rev_004",
            reviewer_name="AI_Developer_99",
            rating=5,
            content="Amazing performance for training models! Worth every penny.",
            helpful_count=45,
            verified_purchase=True
        ),
        Review(
            product_id=4,
            aliexpress_review_id="rev_005",
            reviewer_name="GamerPro",
            rating=4,
            content="Great card but runs hot. Make sure you have good cooling.",
            helpful_count=22,
            verified_purchase=True
        ),
        Review(
            product_id=4,
            aliexpress_review_id="rev_006",
            reviewer_name="TechEnthusiast",
            rating=3,
            content="Good performance but overpriced compared to competitors.",
            helpful_count=15,
            verified_purchase=False
        ),
    ]
    
    for review in reviews:
        db.add(review)
    
    await db.commit()
    print(f"✅ Added {len(reviews)} reviews")


async def seed_hardware_components(db: AsyncSession):
    """Add sample hardware components"""
    components = [
        HardwareComponent(
            name="NVIDIA RTX 5080 24GB",
            category="GPU",
            brand="NVIDIA",
            model="RTX 5080",
            specs={"memory": "24GB", "tdp": 450, "clock": "2.5GHz", "pci": "5.0"},
            price=1299.99,
            aliexpress_url="https://aliexpress.com/item/gpu-001.html",
            compatibility_tags=["high_end", "ai_workstation", "gaming"],
            rating=4.6
        ),
        HardwareComponent(
            name="AMD Ryzen 9 9950X",
            category="CPU",
            brand="AMD",
            model="9950X",
            specs={"cores": 16, "threads": 32, "socket": "AM5", "tdp": 170, "ddr_support": "DDR5"},
            price=649.99,
            aliexpress_url="https://aliexpress.com/item/cpu-001.html",
            compatibility_tags=["high_end", "am5"],
            rating=4.8
        ),
        HardwareComponent(
            name="G.Skill Trident Z5 64GB DDR5",
            category="RAM",
            brand="G.Skill",
            model="Trident Z5",
            specs={"capacity": "64GB", "speed": "6400MHz", "ddr_version": "DDR5", "channels": 2},
            price=299.99,
            aliexpress_url="https://aliexpress.com/item/ram-001.html",
            compatibility_tags=["ddr5", "high_speed"],
            rating=4.7
        ),
        HardwareComponent(
            name="ASUS ProArt X670E-Creator",
            category="Motherboard",
            brand="ASUS",
            model="ProArt X670E",
            specs={"socket": "AM5", "ddr_support": "DDR5", "form_factor": "ATX", "pci_slots": 4},
            price=449.99,
            aliexpress_url="https://aliexpress.com/item/mb-001.html",
            compatibility_tags=["am5", "ddr5", "creator"],
            rating=4.5
        ),
        HardwareComponent(
            name="Corsair RM1000x PSU",
            category="PSU",
            brand="Corsair",
            model="RM1000x",
            specs={"wattage": 1000, "efficiency": "80+ Gold", "modular": True},
            price=189.99,
            aliexpress_url="https://aliexpress.com/item/psu-001.html",
            compatibility_tags=["1000w", "gold"],
            rating=4.8
        ),
        HardwareComponent(
            name="Samsung 990 Pro 2TB",
            category="Storage",
            brand="Samsung",
            model="990 Pro",
            specs={"capacity": "2TB", "interface": "NVMe", "read_speed": "7450MB/s"},
            price=179.99,
            aliexpress_url="https://aliexpress.com/item/ssd-001.html",
            compatibility_tags=["nvme", "fast"],
            rating=4.7
        ),
        HardwareComponent(
            name="Noctua NH-D15 Chromax",
            category="Cooling",
            brand="Noctua",
            model="NH-D15",
            specs={"type": "Air", "tdp": 250, "height": "165mm"},
            price=109.99,
            aliexpress_url="https://aliexpress.com/item/cooler-001.html",
            compatibility_tags=["air", "quiet"],
            rating=4.9
        ),
        HardwareComponent(
            name="Fractal Design Define 7",
            category="Case",
            brand="Fractal Design",
            model="Define 7",
            specs={"form_factor": "ATX", "type": "Mid Tower", "noise_dampening": True},
            price=189.99,
            aliexpress_url="https://aliexpress.com/item/case-001.html",
            compatibility_tags=["atx", "silent"],
            rating=4.6
        ),
    ]
    
    for component in components:
        db.add(component)
    
    await db.commit()
    print(f"✅ Added {len(components)} hardware components")


async def seed_seller_quality(db: AsyncSession):
    """Add seller quality data"""
    sellers = [
        SellerQuality(
            store_name="ShabbatStore",
            overall_score=92.5,
            store_age_months=48,
            positive_feedback_rate=96.5,
            shipping_speed_score=85.0,
            risk_level="low",
            review_authenticity_score=88.0
        ),
        SellerQuality(
            store_name="TechWholesale",
            overall_score=78.3,
            store_age_months=24,
            positive_feedback_rate=89.2,
            shipping_speed_score=70.0,
            risk_level="medium",
            review_authenticity_score=75.0
        ),
        SellerQuality(
            store_name="KosherGadgets",
            overall_score=88.0,
            store_age_months=36,
            positive_feedback_rate=94.0,
            shipping_speed_score=80.0,
            risk_level="low",
            review_authenticity_score=85.0
        ),
    ]
    
    for seller in sellers:
        db.add(seller)
    
    await db.commit()
    print(f"✅ Added {len(sellers)} seller quality records")


async def seed_kosher_categories(db: AsyncSession):
    """Initialize kosher categories"""
    await KosherService.init_kosher_categories(db)
    print("✅ Initialized kosher categories")


async def main():
    """Main seed function"""
    print("🌱 Seeding database...")
    
    await init_db()
    
    async with AsyncSessionLocal() as db:
        try:
            await seed_products(db)
            await seed_reviews(db)
            await seed_hardware_components(db)
            await seed_seller_quality(db)
            await seed_kosher_categories(db)
            
            print("\n✨ Database seeded successfully!")
            print("\nYou can now start the server with:")
            print("  python main.py")
            print("\nThen visit:")
            print("  http://localhost:8000/docs")
            
        except Exception as e:
            print(f"❌ Error seeding database: {e}")
            await db.rollback()
            raise


if __name__ == "__main__":
    asyncio.run(main())
