from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from app.database import get_db
from app.services.advanced_hardware_service import (
    AdvancedHardwareConfigurator,
    WorkstationPurpose,
    BuildRequirements
)

router = APIRouter()


class BuildRequest(BaseModel):
    purpose: str  # ai_training, ai_inference, gaming_4k, gaming_1440p, etc.
    budget: float
    min_gpu_vram: int = None
    min_cores: int = None
    min_ram: int = None
    preferred_brand: str = None
    form_factor: str = "ATX"
    silent_priority: bool = False
    rgb_preference: bool = False


class BuildResponse(BaseModel):
    purpose: str
    budget: float
    total_price: float
    budget_utilization: float
    performance_score: float
    is_valid: bool
    components: dict
    compatibility_issues: list
    warnings: int
    errors: int


@router.post("/build-workstation", response_model=BuildResponse)
async def build_workstation(
    request: BuildRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Build a precise workstation based on purpose and budget
    
    - **purpose**: ai_training, ai_inference, gaming_4k, gaming_1440p, video_editing, rendering_3d, development, office
    - **budget**: Total budget in USD
    - **min_gpu_vram**: Minimum GPU VRAM in GB (optional)
    - **min_cores**: Minimum CPU cores (optional)
    - **min_ram**: Minimum RAM in GB (optional)
    """
    try:
        purpose = WorkstationPurpose(request.purpose)
    except ValueError:
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid purpose. Valid options: {[p.value for p in WorkstationPurpose]}"
        )
    
    requirements = BuildRequirements(
        purpose=purpose,
        budget=request.budget,
        min_gpu_vram=request.min_gpu_vram,
        min_cores=request.min_cores,
        min_ram=request.min_ram,
        preferred_brand=request.preferred_brand,
        form_factor=request.form_factor,
        silent_priority=request.silent_priority,
        rgb_preference=request.rgb_preference
    )
    
    # Build workstation
    components, issues, total_price = await AdvancedHardwareConfigurator.build_precise_workstation(
        db, requirements
    )
    
    # Generate report
    report = AdvancedHardwareConfigurator.generate_build_report(
        components, issues, total_price, requirements
    )
    
    return BuildResponse(
        purpose=report['purpose'],
        budget=report['budget'],
        total_price=report['total_price'],
        budget_utilization=report['budget_utilization'],
        performance_score=report['performance_score'],
        is_valid=report['is_valid'],
        components=report['components'],
        compatibility_issues=report['compatibility_issues'],
        warnings=report['warnings'],
        errors=report['errors']
    )


@router.get("/purposes")
async def get_purposes():
    """Get available workstation build purposes"""
    return {
        "purposes": [
            {
                "id": "ai_training",
                "name": "AI Training Workstation",
                "description": "לימוד מודלי AI גדולים - דורש GPU חזק עם הרבה VRAM",
                "icon": "🧠",
                "budget_range": "$3000-$8000"
            },
            {
                "id": "ai_inference",
                "name": "AI Inference Server",
                "description": "הרצת מודלים מקומיים - אופטימלי לסטארטאפים",
                "icon": "⚡",
                "budget_range": "$2000-$5000"
            },
            {
                "id": "gaming_4k",
                "name": "4K Gaming PC",
                "description": "גיימינג ברזולוציית 4K Ultra HD",
                "icon": "🎮",
                "budget_range": "$2500-$5000"
            },
            {
                "id": "gaming_1440p",
                "name": "1440p Gaming PC",
                "description": "גיימינג ברזולוציית 1440p במסגרת תקציב",
                "icon": "🎯",
                "budget_range": "$1200-$2500"
            },
            {
                "id": "video_editing",
                "name": "Video Editing Workstation",
                "description": "עריכת וידאו 4K ו-VFX",
                "icon": "🎬",
                "budget_range": "$2000-$6000"
            },
            {
                "id": "rendering_3d",
                "name": "3D Rendering Workstation",
                "description": "רינדור תלת מימד ו-CGI",
                "icon": "🎨",
                "budget_range": "$2500-$7000"
            },
            {
                "id": "development",
                "name": "Development Workstation",
                "description": "פיתוח תוכנה, וירטואליזציה, מחקר",
                "icon": "💻",
                "budget_range": "$1500-$4000"
            },
            {
                "id": "office",
                "name": "Office/Productivity PC",
                "description": "מחשב למשרד, אינטרנט, עבודה יומיומית",
                "icon": "📊",
                "budget_range": "$500-$1500"
            }
        ]
    }


@router.get("/build/{build_id}")
async def get_build_details(build_id: int, db: AsyncSession = Depends(get_db)):
    """Get details of a saved build"""
    from sqlalchemy import select
    from app.models import HardwareBuild
    
    result = await db.execute(
        select(HardwareBuild).where(HardwareBuild.id == build_id)
    )
    build = result.scalar_one_or_none()
    
    if not build:
        raise HTTPException(status_code=404, detail="Build not found")
    
    # Get full component details
    components = []
    for comp_id in build.components:
        comp_result = await db.execute(
            select(HardwareComponent).where(HardwareComponent.id == comp_id)
        )
        comp = comp_result.scalar_one_or_none()
        if comp:
            components.append({
                "id": comp.id,
                "name": comp.name,
                "category": comp.category,
                "price": comp.price,
                "specs": comp.specs
            })
    
    return {
        "id": build.id,
        "name": build.name,
        "purpose": build.purpose,
        "budget": build.budget,
        "total_price": build.total_price,
        "compatibility_score": build.compatibility_score,
        "components": components,
        "created_at": build.created_at
    }
