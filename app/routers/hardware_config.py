from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import get_db
from app.models import HardwareComponent, HardwareBuild
from app.schemas import (
    HardwareComponentCreate, 
    HardwareComponentResponse,
    HardwareBuildRequest,
    HardwareBuildResponse
)
from app.services.hardware_service import HardwareService

router = APIRouter()


@router.get("/components", response_model=List[HardwareComponentResponse])
async def get_components(
    category: str = None,
    min_price: float = None,
    max_price: float = None,
    db: AsyncSession = Depends(get_db)
):
    """Get hardware components with optional filters"""
    if category:
        components = await HardwareService.get_components_by_category(
            db, category, min_price, max_price
        )
    else:
        query = select(HardwareComponent)
        if min_price:
            query = query.where(HardwareComponent.price >= min_price)
        if max_price:
            query = query.where(HardwareComponent.price <= max_price)
        result = await db.execute(query)
        components = result.scalars().all()
    
    return components


@router.post("/components", response_model=HardwareComponentResponse)
async def add_component(
    component: HardwareComponentCreate,
    db: AsyncSession = Depends(get_db)
):
    """Add a hardware component"""
    db_component = await HardwareService.add_component(db, component)
    return db_component


@router.get("/components/{component_id}", response_model=HardwareComponentResponse)
async def get_component(
    component_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific component"""
    result = await db.execute(
        select(HardwareComponent).where(HardwareComponent.id == component_id)
    )
    component = result.scalar_one_or_none()
    
    if not component:
        raise HTTPException(status_code=404, detail="Component not found")
    
    return component


@router.post("/build", response_model=HardwareBuildResponse)
async def build_workstation(
    request: HardwareBuildRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Build a custom workstation (AI/Gaming/Office) based on budget
    """
    build = await HardwareService.build_workstation(db, request)
    return build


@router.get("/builds", response_model=List[HardwareBuildResponse])
async def get_builds(
    purpose: str = None,
    db: AsyncSession = Depends(get_db)
):
    """Get saved hardware builds"""
    query = select(HardwareBuild)
    if purpose:
        query = query.where(HardwareBuild.purpose == purpose)
    
    result = await db.execute(query.order_by(HardwareBuild.created_at.desc()))
    builds = result.scalars().all()
    
    return builds


@router.get("/builds/{build_id}", response_model=HardwareBuildResponse)
async def get_build(
    build_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific build with full component details"""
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
            components.append(HardwareComponentResponse.model_validate(comp))
    
    return HardwareBuildResponse(
        id=build.id,
        name=build.name,
        budget=build.budget,
        purpose=build.purpose,
        components=components,
        total_price=build.total_price,
        compatibility_score=build.compatibility_score,
        created_at=build.created_at
    )


@router.get("/categories")
async def get_categories():
    """Get available hardware categories"""
    return {
        "categories": [
            {"id": "CPU", "name": "מעבד", "description": "Central Processing Unit"},
            {"id": "GPU", "name": "כרטיס מסך", "description": "Graphics Card"},
            {"id": "RAM", "name": "זיכרון", "description": "RAM Memory"},
            {"id": "Motherboard", "name": "לוח אם", "description": "Motherboard"},
            {"id": "PSU", "name": "ספק כח", "description": "Power Supply"},
            {"id": "Storage", "name": "אחסון", "description": "SSD/HDD Storage"},
            {"id": "Cooling", "name": "קירור", "description": "CPU/GPU Cooling"},
            {"id": "Case", "name": "מארז", "description": "PC Case"}
        ]
    }


@router.post("/check-compatibility")
async def check_compatibility(
    component_ids: List[int],
    db: AsyncSession = Depends(get_db)
):
    """Check compatibility between multiple components"""
    if len(component_ids) < 2:
        return {"compatible": True, "issues": [], "score": 100}
    
    components = []
    for cid in component_ids:
        result = await db.execute(
            select(HardwareComponent).where(HardwareComponent.id == cid)
        )
        comp = result.scalar_one_or_none()
        if comp:
            components.append(comp)
    
    score = HardwareService._calculate_compatibility(components)
    
    return {
        "compatible": score >= 70,
        "compatibility_score": score,
        "issues": [] if score >= 70 else ["כמה רכיבים עשויים לא להתאים - בדוק חיבורים"],
        "components": [
            {"id": c.id, "name": c.name, "category": c.category} 
            for c in components
        ]
    }
