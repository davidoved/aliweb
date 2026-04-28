from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./aliexpress.db"
    OPENAI_API_KEY: str = ""
    SECRET_KEY: str = "your-secret-key"
    REDIS_URL: str = "redis://localhost:6379/0"
    DEBUG: bool = True
    
    # AliExpress API (if available)
    ALIEXPRESS_API_KEY: str = ""
    ALIEXPRESS_API_SECRET: str = ""
    
    # AI Settings
    AI_MODEL: str = "gpt-4"
    MAX_REVIEW_SUMMARY_TOKENS: int = 1500
    
    # Price Tracking
    PRICE_CHECK_INTERVAL_MINUTES: int = 60
    PRICE_HISTORY_DAYS: int = 90
    
    # AliExpress API Credentials
    ALI_APP_KEY: str = ""
    ALI_APP_SECRET: str = ""
    ALI_TRACKING_ID: str = "ali_smart_finder_v1"
    
    # Affiliate Settings
    AFFILIATE_COMMISSION_RATE: float = 0.05

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()
