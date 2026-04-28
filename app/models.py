from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey, JSON
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    aliexpress_id = Column(String, unique=True, index=True)
    title = Column(String)
    description = Column(Text)
    category = Column(String, index=True)
    subcategory = Column(String)
    price = Column(Float)
    original_price = Column(Float, nullable=True)
    currency = Column(String, default="USD")
    rating = Column(Float)
    review_count = Column(Integer, default=0)
    store_name = Column(String)
    store_rating = Column(Float)
    kosher_tags = Column(JSON, default=list)  # For Kosher Tech feature
    specs = Column(JSON, default=dict)
    image_url = Column(String)
    product_url = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    reviews = relationship("Review", back_populates="product", cascade="all, delete-orphan")
    price_history = relationship("PriceHistory", back_populates="product", cascade="all, delete-orphan")
    ai_summary = relationship("AIReviewSummary", back_populates="product", uselist=False, cascade="all, delete-orphan")


class Review(Base):
    __tablename__ = "reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    aliexpress_review_id = Column(String, unique=True)
    reviewer_name = Column(String)
    rating = Column(Integer)
    content = Column(Text)
    helpful_count = Column(Integer, default=0)
    verified_purchase = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    product = relationship("Product", back_populates="reviews")


class AIReviewSummary(Base):
    __tablename__ = "ai_review_summaries"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), unique=True)
    pros = Column(JSON)  # List of 3 reasons to buy
    cons = Column(JSON)  # List of 3 reasons to skip
    sentiment_score = Column(Float)
    key_themes = Column(JSON)
    summary_text = Column(Text)
    generated_at = Column(DateTime, default=datetime.utcnow)
    
    product = relationship("Product", back_populates="ai_summary")


class PriceHistory(Base):
    __tablename__ = "price_history"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    price = Column(Float)
    currency = Column(String, default="USD")
    recorded_at = Column(DateTime, default=datetime.utcnow)
    is_all_time_low = Column(Boolean, default=False)
    
    product = relationship("Product", back_populates="price_history")


class PriceAlert(Base):
    __tablename__ = "price_alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    target_price = Column(Float)
    email = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    triggered_at = Column(DateTime, nullable=True)


class HardwareComponent(Base):
    __tablename__ = "hardware_components"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    category = Column(String, index=True)  # CPU, GPU, RAM, etc.
    brand = Column(String)
    model = Column(String)
    specs = Column(JSON)  # Technical specifications
    price = Column(Float)
    aliexpress_url = Column(String)
    compatibility_tags = Column(JSON)  # For matching components
    rating = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)


class HardwareBuild(Base):
    __tablename__ = "hardware_builds"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    budget = Column(Float)
    purpose = Column(String)  # AI Workstation, Gaming, etc.
    components = Column(JSON)  # List of component IDs
    total_price = Column(Float)
    compatibility_score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)


class SellerQuality(Base):
    __tablename__ = "seller_quality"
    
    id = Column(Integer, primary_key=True, index=True)
    store_name = Column(String, unique=True, index=True)
    overall_score = Column(Float)  # 0-100
    store_age_months = Column(Integer)
    positive_feedback_rate = Column(Float)
    shipping_speed_score = Column(Float)
    response_rate = Column(Float)
    risk_level = Column(String)  # low, medium, high
    review_authenticity_score = Column(Float)  # Bot detection
    last_updated = Column(DateTime, default=datetime.utcnow)


class KosherCategory(Base):
    __tablename__ = "kosher_categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    description = Column(Text)
    halachic_requirements = Column(JSON)
    product_tags = Column(JSON)
