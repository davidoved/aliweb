from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class ProductBase(BaseModel):
    title: str
    category: str
    price: float
    rating: Optional[float] = None
    store_name: str


class ProductCreate(ProductBase):
    aliexpress_id: str
    description: Optional[str] = None
    subcategory: Optional[str] = None
    currency: str = "USD"
    review_count: int = 0
    store_rating: Optional[float] = None
    kosher_tags: List[str] = []
    specs: Dict[str, Any] = {}
    image_url: Optional[str] = None
    product_url: Optional[str] = None


class ProductResponse(ProductBase):
    id: int
    aliexpress_id: str
    description: Optional[str] = None
    kosher_tags: List[str] = []
    specs: Dict[str, Any] = {}
    image_url: Optional[str] = None
    affiliate_link: Optional[str] = None
    commission_rate: Optional[float] = None
    discount_percentage: Optional[int] = None
    original_price: Optional[float] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class ReviewBase(BaseModel):
    rating: int
    content: str


class ReviewCreate(ReviewBase):
    aliexpress_review_id: str
    reviewer_name: str
    helpful_count: int = 0
    verified_purchase: bool = False


class ReviewResponse(ReviewBase):
    id: int
    reviewer_name: str
    helpful_count: int
    verified_purchase: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class AIReviewSummaryResponse(BaseModel):
    product_id: int
    pros: List[str]  # 3 reasons to buy
    cons: List[str]  # 3 reasons to skip
    sentiment_score: float
    key_themes: List[str]
    summary_text: str
    generated_at: datetime
    
    class Config:
        from_attributes = True


class PriceHistoryResponse(BaseModel):
    price: float
    recorded_at: datetime
    is_all_time_low: bool
    
    class Config:
        from_attributes = True


class PriceAlertCreate(BaseModel):
    product_id: int
    target_price: float
    email: str


class PriceAlertResponse(PriceAlertCreate):
    id: int
    is_active: bool
    created_at: datetime
    triggered_at: Optional[datetime]
    
    class Config:
        from_attributes = True


class HardwareComponentBase(BaseModel):
    name: str
    category: str
    brand: str
    model: str
    price: float


class HardwareComponentCreate(HardwareComponentBase):
    specs: Dict[str, Any] = {}
    aliexpress_url: Optional[str] = None
    compatibility_tags: List[str] = []
    rating: Optional[float] = None


class HardwareComponentResponse(HardwareComponentBase):
    id: int
    specs: Dict[str, Any]
    compatibility_tags: List[str]
    rating: Optional[float]
    
    class Config:
        from_attributes = True


class HardwareBuildRequest(BaseModel):
    budget: float
    purpose: str  # "AI Workstation", "Gaming", "Office", etc.
    preferred_brands: List[str] = []


class HardwareBuildResponse(BaseModel):
    id: int
    name: str
    budget: float
    purpose: str
    components: List[HardwareComponentResponse]
    total_price: float
    compatibility_score: float
    created_at: datetime
    
    class Config:
        from_attributes = True


class SellerQualityResponse(BaseModel):
    store_name: str
    overall_score: float
    store_age_months: int
    positive_feedback_rate: float
    shipping_speed_score: float
    risk_level: str
    review_authenticity_score: float
    
    class Config:
        from_attributes = True


class KosherCategoryResponse(BaseModel):
    id: int
    name: str
    description: str
    halachic_requirements: List[str]
    product_tags: List[str]
    
    class Config:
        from_attributes = True


class ProductSearchFilters(BaseModel):
    category: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    min_rating: Optional[float] = None
    kosher_only: bool = False
    kosher_category: Optional[str] = None
