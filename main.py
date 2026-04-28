from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.database import init_db
from app.routers import (
    products, reviews, price_tracking, hardware_config, quality,
    advanced_hardware, lifestyle, value_analysis
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title="AliExpress Smart Shopping Platform",
    description="AI-powered review aggregation, price tracking, and hardware configuration",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router, prefix="/api/products", tags=["products"])
app.include_router(reviews.router, prefix="/api/reviews", tags=["reviews"])
app.include_router(price_tracking.router, prefix="/api/price-tracking", tags=["price-tracking"])
app.include_router(hardware_config.router, prefix="/api/hardware", tags=["hardware-config"])
app.include_router(quality.router, prefix="/api/quality", tags=["quality"])

# New advanced routers
app.include_router(advanced_hardware.router, prefix="/api/workstation", tags=["advanced-hardware"])
app.include_router(lifestyle.router, prefix="/api/lifestyle", tags=["lifestyle-curator"])
app.include_router(value_analysis.router, prefix="/api/value", tags=["value-analyzer"])


@app.get("/")
async def root():
    return {"message": "AliExpress Smart Shopping API", "docs": "/docs"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
