from typing import List, Dict, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from app.models import HardwareComponent, HardwareBuild
from app.schemas import (
    HardwareComponentCreate, 
    HardwareComponentResponse,
    HardwareBuildRequest,
    HardwareBuildResponse
)


class HardwareService:
    """Service for hardware configuration and compatibility matching"""
    
    # Compatibility rules
    COMPATIBILITY_RULES = {
        "CPU": {
            "required_with": ["Motherboard", "RAM"],
            "socket_must_match": "Motherboard"
        },
        "Motherboard": {
            "required_with": ["CPU", "RAM"],
            "form_factors": ["ATX", "Micro-ATX", "Mini-ITX"]
        },
        "GPU": {
            "required_with": [],
            "pci_requirement": "PCIe 4.0/5.0"
        },
        "RAM": {
            "required_with": ["Motherboard", "CPU"],
            "ddr_version": ["DDR4", "DDR5"]
        },
        "PSU": {
            "required_with": ["GPU", "CPU"],
            "wattage_calc": "GPU_TDP + CPU_TDP + 100"
        },
        "Storage": {
            "required_with": ["Motherboard"],
            "interface": ["SATA", "NVMe"]
        },
        "Cooling": {
            "required_with": ["CPU"],
            "types": ["Air", "Liquid", "AIO"]
        },
        "Case": {
            "required_with": ["Motherboard"],
            "must_fit": "Motherboard form factor"
        }
    }
    
    @staticmethod
    async def add_component(
        db: AsyncSession, 
        component: HardwareComponentCreate
    ) -> HardwareComponent:
        """Add a new hardware component"""
        db_component = HardwareComponent(**component.model_dump())
        db.add(db_component)
        await db.commit()
        await db.refresh(db_component)
        return db_component
    
    @staticmethod
    async def get_components_by_category(
        db: AsyncSession, 
        category: str,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None
    ) -> List[HardwareComponent]:
        """Get components by category with optional price filter"""
        query = select(HardwareComponent).where(HardwareComponent.category == category)
        
        if min_price is not None:
            query = query.where(HardwareComponent.price >= min_price)
        if max_price is not None:
            query = query.where(HardwareComponent.price <= max_price)
        
        query = query.order_by(HardwareComponent.rating.desc())
        
        result = await db.execute(query)
        return result.scalars().all()
    
    @staticmethod
    async def build_workstation(
        db: AsyncSession, 
        request: HardwareBuildRequest
    ) -> HardwareBuildResponse:
        """
        Build an AI workstation based on budget and requirements
        """
        budget = request.budget
        purpose = request.purpose
        
        # Budget allocation based on purpose
        allocation = HardwareService._get_budget_allocation(purpose, budget)
        
        selected_components = []
        total_price = 0.0
        
        # Priority order for AI workstation
        priority_categories = ["GPU", "CPU", "RAM", "Motherboard", "PSU", "Storage", "Cooling", "Case"]
        
        for category in priority_categories:
            category_budget = allocation.get(category, budget * 0.1)
            
            component = await HardwareService._find_best_component(
                db, category, category_budget, request.preferred_brands
            )
            
            if component:
                selected_components.append(component)
                total_price += component.price
        
        # Calculate compatibility score
        compatibility_score = HardwareService._calculate_compatibility(selected_components)
        
        # Save build
        build = HardwareBuild(
            name=f"{purpose} Build - ${total_price:.0f}",
            budget=budget,
            purpose=purpose,
            components=[c.id for c in selected_components],
            total_price=total_price,
            compatibility_score=compatibility_score
        )
        db.add(build)
        await db.commit()
        await db.refresh(build)
        
        return HardwareBuildResponse(
            id=build.id,
            name=build.name,
            budget=build.budget,
            purpose=build.purpose,
            components=[HardwareComponentResponse.model_validate(c) for c in selected_components],
            total_price=build.total_price,
            compatibility_score=build.compatibility_score,
            created_at=build.created_at
        )
    
    @staticmethod
    def _get_budget_allocation(purpose: str, budget: float) -> Dict[str, float]:
        """Determine budget allocation by component category"""
        if purpose == "AI Workstation":
            # AI needs powerful GPU
            return {
                "GPU": budget * 0.50,  # 50% for GPU
                "CPU": budget * 0.15,
                "RAM": budget * 0.12,
                "Motherboard": budget * 0.08,
                "PSU": budget * 0.06,
                "Storage": budget * 0.05,
                "Cooling": budget * 0.03,
                "Case": budget * 0.01
            }
        elif purpose == "Gaming":
            return {
                "GPU": budget * 0.40,
                "CPU": budget * 0.20,
                "RAM": budget * 0.10,
                "Motherboard": budget * 0.10,
                "PSU": budget * 0.07,
                "Storage": budget * 0.06,
                "Cooling": budget * 0.04,
                "Case": budget * 0.03
            }
        else:  # Office/General
            return {
                "CPU": budget * 0.25,
                "RAM": budget * 0.15,
                "Storage": budget * 0.15,
                "Motherboard": budget * 0.15,
                "GPU": budget * 0.10,
                "PSU": budget * 0.10,
                "Case": budget * 0.08,
                "Cooling": budget * 0.02
            }
    
    @staticmethod
    async def _find_best_component(
        db: AsyncSession,
        category: str,
        budget: float,
        preferred_brands: List[str]
    ) -> Optional[HardwareComponent]:
        """Find the best component within budget"""
        query = select(HardwareComponent).where(and_(
            HardwareComponent.category == category,
            HardwareComponent.price <= budget
        ))
        
        if preferred_brands:
            query = query.where(HardwareComponent.brand.in_(preferred_brands))
        
        # Prioritize by rating, then by specs score
        query = query.order_by(
            HardwareComponent.rating.desc(),
            HardwareComponent.price.desc()
        )
        
        result = await db.execute(query.limit(1))
        return result.scalar_one_or_none()
    
    @staticmethod
    def _calculate_compatibility(components: List[HardwareComponent]) -> float:
        """Calculate compatibility score between components"""
        if len(components) < 2:
            return 100.0
        
        score = 100.0
        component_dict = {c.category: c for c in components}
        
        # Check specific compatibility rules
        if "CPU" in component_dict and "Motherboard" in component_dict:
            cpu = component_dict["CPU"]
            motherboard = component_dict["Motherboard"]
            
            # Check socket compatibility
            cpu_socket = cpu.specs.get("socket", "")
            mb_socket = motherboard.specs.get("socket", "")
            if cpu_socket and mb_socket and cpu_socket != mb_socket:
                score -= 30
        
        if "RAM" in component_dict and "Motherboard" in component_dict:
            ram = component_dict["RAM"]
            motherboard = component_dict["Motherboard"]
            
            # Check DDR version compatibility
            ram_ddr = ram.specs.get("ddr_version", "")
            mb_ddr = motherboard.specs.get("ddr_support", "")
            if ram_ddr and mb_ddr and ram_ddr != mb_ddr:
                score -= 30
        
        if "GPU" in component_dict and "PSU" in component_dict:
            gpu = component_dict["GPU"]
            psu = component_dict["PSU"]
            
            # Check power requirements
            gpu_tdp = gpu.specs.get("tdp", 0)
            psu_wattage = psu.specs.get("wattage", 0)
            if gpu_tdp and psu_wattage and psu_wattage < gpu_tdp + 100:
                score -= 25
        
        return max(0, score)
    
    @staticmethod
    def check_component_compatibility(comp1: HardwareComponent, comp2: HardwareComponent) -> Dict:
        """Check compatibility between two specific components"""
        issues = []
        is_compatible = True
        
        # Check based on category pairs
        if comp1.category == "CPU" and comp2.category == "Motherboard":
            if comp1.specs.get("socket") != comp2.specs.get("socket"):
                issues.append(f"Socket mismatch: {comp1.specs.get('socket')} vs {comp2.specs.get('socket')}")
                is_compatible = False
        
        elif comp1.category == "RAM" and comp2.category == "Motherboard":
            if comp1.specs.get("ddr_version") != comp2.specs.get("ddr_support"):
                issues.append(f"DDR version mismatch")
                is_compatible = False
        
        return {
            "is_compatible": is_compatible,
            "issues": issues,
            "warnings": []
        }
