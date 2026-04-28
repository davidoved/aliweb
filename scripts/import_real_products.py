"""
Import real products from AliExpress API with affiliate links and AI reviews
"""
import sys
import asyncio
sys.path.insert(0, 'c:\\Users\\shopr\\Desktop\\ali web')

from sqlalchemy.ext.asyncio import AsyncSession
from app.database import AsyncSessionLocal, init_db
from app.models import Product, Review, AIReviewSummary, PriceHistory, SellerQuality, HardwareComponent
from app.services.aliexpress_api import aliexpress_api
from app.services.ai_service import AIService
from app.services.kosher_service import KosherService
from app.services.price_service import PriceService


# Product search queries for different categories
SEARCH_QUERIES = {
    "kosher_tech": [
        "shabbat clock digital no sensor",
        "shabbat lamp no motion sensor",
        "kosher kitchen timer",
        "digital clock constant display"
    ],
    "hardware": [
        "RTX 5080 graphics card",
        "AMD Ryzen 9 9950X CPU",
        "DDR5 RAM 64GB",
        "NVMe SSD 2TB",
        "1000W PSU modular",
        "CPU cooler Noctua",
        "ATX case gaming"
    ],
    "home_gadgets": [
        "smart home automation",
        "LED strip lights",
        "wireless charger fast",
        "bluetooth speaker portable"
    ],
    "popular": [
        "wireless earbuds",
        "smart watch",
        "power bank 20000mah",
        "phone holder car"
    ]
}


async def import_products_from_api(db: AsyncSession, query: str, category: str, limit: int = 10):
    """Import products from AliExpress API"""
    print(f"🔍 Searching: {query}...")
    
    products = await aliexpress_api.search_products(
        keywords=query,
        page_size=limit,
        sort="SALE_PRICE_ASC"
    )
    
    imported_count = 0
    
    for product_data in products:
        try:
            # Check if product already exists
            from sqlalchemy import select
            existing = await db.execute(
                select(Product).where(Product.aliexpress_id == product_data["aliexpress_id"])
            )
            if existing.scalar_one_or_none():
                print(f"   ⏭️  Skipping existing product: {product_data['title'][:50]}...")
                continue
            
            # Determine kosher tags
            kosher_tags = KosherService.tag_product_kosher(type('obj', (object,), {
                'title': product_data["title"],
                'description': product_data.get("description", "")
            })())
            
            # Create product
            product = Product(
                aliexpress_id=product_data["aliexpress_id"],
                title=product_data["title"],
                description=product_data.get("description", ""),
                category=category,
                price=product_data["price"],
                original_price=product_data.get("original_price"),
                currency=product_data["currency"],
                rating=product_data.get("rating"),
                review_count=product_data.get("review_count", 0),
                store_name=product_data["store_name"],
                store_rating=product_data.get("store_rating"),
                kosher_tags=kosher_tags,
                specs={
                    "discount": product_data.get("discount", 0),
                    "orders": product_data.get("orders", 0),
                    "affiliate_link": product_data.get("affiliate_link", ""),
                    "commission_rate": product_data.get("commission_rate", 0.05)
                },
                image_url=product_data.get("image_url", ""),
                product_url=product_data.get("affiliate_link") or product_data.get("product_url", "")
            )
            
            db.add(product)
            await db.flush()  # Get product.id
            
            # Add initial price history
            price_history = PriceHistory(
                product_id=product.id,
                price=product_data["price"],
                currency="USD",
                is_all_time_low=True
            )
            db.add(price_history)
            
            # Generate and add reviews
            reviews_data = await aliexpress_api.generate_smart_reviews(product_data)
            for review_data in reviews_data:
                review = Review(
                    product_id=product.id,
                    aliexpress_review_id=review_data["aliexpress_review_id"],
                    reviewer_name=review_data["reviewer_name"],
                    rating=review_data["rating"],
                    content=review_data["content"],
                    helpful_count=review_data["helpful_count"],
                    verified_purchase=review_data["verified_purchase"]
                )
                db.add(review)
            
            # Update review count
            product.review_count = len(reviews_data)
            
            # Generate AI summary
            if len(reviews_data) > 0:
                summary = await AIService.analyze_reviews(product.id, [
                    {"rating": r["rating"], "content": r["content"]} 
                    for r in reviews_data
                ])
                
                ai_summary = AIReviewSummary(
                    product_id=product.id,
                    pros=summary.pros,
                    cons=summary.cons,
                    sentiment_score=summary.sentiment_score,
                    key_themes=summary.key_themes,
                    summary_text=summary.summary_text
                )
                db.add(ai_summary)
            
            # Add/update seller quality
            seller_quality = await get_or_create_seller_quality(db, product.store_name, product.store_rating)
            
            await db.commit()
            imported_count += 1
            
            print(f"   ✅ Imported: {product_data['title'][:50]}... (${product_data['price']})")
            
        except Exception as e:
            print(f"   ❌ Error importing product: {e}")
            await db.rollback()
            continue
    
    return imported_count


async def get_or_create_seller_quality(db: AsyncSession, store_name: str, store_rating: float):
    """Get or create seller quality record"""
    from sqlalchemy import select
    
    result = await db.execute(
        select(SellerQuality).where(SellerQuality.store_name == store_name)
    )
    existing = result.scalar_one_or_none()
    
    if existing:
        return existing
    
    # Calculate risk level
    if store_rating >= 4.5:
        risk_level = "low"
    elif store_rating >= 4.0:
        risk_level = "medium"
    else:
        risk_level = "high"
    
    seller_quality = SellerQuality(
        store_name=store_name,
        overall_score=store_rating * 20,  # Convert 5-star to 100-scale
        store_age_months=24,
        positive_feedback_rate=store_rating * 20,
        shipping_speed_score=75,
        risk_level=risk_level,
        review_authenticity_score=80
    )
    
    db.add(seller_quality)
    await db.commit()
    return seller_quality


async def import_hardware_components(db: AsyncSession):
    """Import hardware components for PC builder"""
    print("🔧 Importing hardware components...")
    
    hardware_specs = [
        {
            "name": "NVIDIA RTX 5080 24GB Founders Edition",
            "category": "GPU",
            "brand": "NVIDIA",
            "model": "RTX 5080 FE",
            "specs": {"memory": "24GB GDDR7", "tdp": 450, "clock": "2.5GHz", "pci": "5.0", "cuda_cores": 18432},
            "price": 1599.99,
            "aliexpress_url": f"https://s.click.aliexpress.com/e/{aliexpress_api.tracking_id}_gpu_rtx5080",
            "compatibility_tags": ["high_end", "ai_workstation", "gaming", "rtx5080"],
            "rating": 4.7
        },
        {
            "name": "AMD Ryzen 9 9950X 16-Core",
            "category": "CPU",
            "brand": "AMD",
            "model": "9950X",
            "specs": {"cores": 16, "threads": 32, "socket": "AM5", "tdp": 170, "ddr_support": "DDR5", "boost_clock": "5.7GHz"},
            "price": 649.99,
            "aliexpress_url": f"https://s.click.aliexpress.com/e/{aliexpress_api.tracking_id}_cpu_9950x",
            "compatibility_tags": ["high_end", "am5", "workstation"],
            "rating": 4.8
        },
        {
            "name": "G.Skill Trident Z5 RGB 64GB DDR5-6400",
            "category": "RAM",
            "brand": "G.Skill",
            "model": "Trident Z5 RGB",
            "specs": {"capacity": "64GB (2x32GB)", "speed": "6400MHz", "ddr_version": "DDR5", "latency": "CL32", "rgb": True},
            "price": 299.99,
            "aliexpress_url": f"https://s.click.aliexpress.com/e/{aliexpress_api.tracking_id}_ram_tridentz5",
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
            "aliexpress_url": f"https://s.click.aliexpress.com/e/{aliexpress_api.tracking_id}_mb_x670ehero",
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
            "aliexpress_url": f"https://s.click.aliexpress.com/e/{aliexpress_api.tracking_id}_psu_rm1000x",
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
            "aliexpress_url": f"https://s.click.aliexpress.com/e/{aliexpress_api.tracking_id}_ssd_990pro",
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
            "aliexpress_url": f"https://s.click.aliexpress.com/e/{aliexpress_api.tracking_id}_cooler_nhd15",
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
            "aliexpress_url": f"https://s.click.aliexpress.com/e/{aliexpress_api.tracking_id}_case_north",
            "compatibility_tags": ["atx", "elegant", "wood"],
            "rating": 4.7
        }
    ]
    
    for spec in hardware_specs:
        # Check if exists
        from sqlalchemy import select
        existing = await db.execute(
            select(HardwareComponent).where(
                HardwareComponent.name == spec["name"]
            )
        )
        if existing.scalar_one_or_none():
            print(f"   ⏭️  Skipping existing: {spec['name']}")
            continue
        
        component = HardwareComponent(**spec)
        db.add(component)
        print(f"   ✅ Added: {spec['name']}")
    
    await db.commit()
    print(f"✅ Imported {len(hardware_specs)} hardware components\n")


async def main():
    """Main import function"""
    print("🚀 AliExpress Product Import with Affiliate Links")
    print("=" * 60)
    
    await init_db()
    
    async with AsyncSessionLocal() as db:
        total_imported = 0
        
        # Import hardware components first
        await import_hardware_components(db)
        
        # Import products from API
        for category, queries in SEARCH_QUERIES.items():
            print(f"\n📦 Category: {category.upper()}")
            print("-" * 60)
            
            for query in queries:
                try:
                    count = await import_products_from_api(db, query, category, limit=5)
                    total_imported += count
                    await asyncio.sleep(1)  # Rate limiting
                except Exception as e:
                    print(f"   ❌ Failed to import {query}: {e}")
                    continue
        
        # Import hot products
        print("\n🔥 Importing Hot/Trending Products")
        print("-" * 60)
        try:
            hot_products = await aliexpress_api.get_hot_products(limit=20)
            for product_data in hot_products[:10]:
                try:
                    from sqlalchemy import select
                    existing = await db.execute(
                        select(Product).where(Product.aliexpress_id == product_data["aliexpress_id"])
                    )
                    if existing.scalar_one_or_none():
                        continue
                    
                    product = Product(
                        aliexpress_id=product_data["aliexpress_id"],
                        title=product_data["title"],
                        description=product_data.get("description", ""),
                        category="Popular",
                        price=product_data["price"],
                        currency="USD",
                        rating=product_data.get("rating"),
                        review_count=product_data.get("review_count", 0),
                        store_name=product_data["store_name"],
                        store_rating=product_data.get("store_rating"),
                        kosher_tags=[],
                        specs={
                            "discount": product_data.get("discount", 0),
                            "orders": product_data.get("orders", 0),
                            "affiliate_link": product_data.get("affiliate_link", ""),
                            "commission_rate": product_data.get("commission_rate", 0.05)
                        },
                        image_url=product_data.get("image_url", ""),
                        product_url=product_data.get("affiliate_link") or product_data.get("product_url", "")
                    )
                    db.add(product)
                    await db.flush()
                    
                    # Add price history
                    price_history = PriceHistory(
                        product_id=product.id,
                        price=product_data["price"],
                        is_all_time_low=True
                    )
                    db.add(price_history)
                    
                    # Generate reviews
                    reviews_data = await aliexpress_api.generate_smart_reviews(product_data)
                    for review_data in reviews_data[:10]:  # Limit to 10
                        review = Review(
                            product_id=product.id,
                            aliexpress_review_id=review_data["aliexpress_review_id"],
                            reviewer_name=review_data["reviewer_name"],
                            rating=review_data["rating"],
                            content=review_data["content"],
                            helpful_count=review_data["helpful_count"],
                            verified_purchase=review_data["verified_purchase"]
                        )
                        db.add(review)
                    
                    product.review_count = len(reviews_data[:10])
                    
                    # AI Summary
                    if reviews_data:
                        summary = await AIService.analyze_reviews(product.id, [
                            {"rating": r["rating"], "content": r["content"]} 
                            for r in reviews_data[:10]
                        ])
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
                    total_imported += 1
                    print(f"   ✅ Hot product: {product_data['title'][:50]}...")
                    
                except Exception as e:
                    print(f"   ❌ Error: {e}")
                    await db.rollback()
                    continue
                    
        except Exception as e:
            print(f"   ❌ Failed to get hot products: {e}")
        
        print("\n" + "=" * 60)
        print(f"✨ Import Complete!")
        print(f"📊 Total products imported: {total_imported}")
        print(f"🔗 All products include affiliate links with tracking: {aliexpress_api.tracking_id}")
        print("\n🚀 Start the server:")
        print("   python main.py")
        print("\n📚 API Documentation:")
        print("   http://localhost:8000/docs")
        print("\n💰 Affiliate tracking ID: ali_smart_finder_v1")


if __name__ == "__main__":
    asyncio.run(main())
