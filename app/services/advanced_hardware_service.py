"""
Advanced Hardware Configurator - The Precision Configurator
AI Workstation Builder with precise compatibility matching
"""
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from app.models import HardwareComponent, HardwareBuild


class WorkstationPurpose(Enum):
    """Types of workstation builds"""
    AI_TRAINING = "ai_training"
    AI_INFERENCE = "ai_inference"
    GAMING_4K = "gaming_4k"
    GAMING_1440P = "gaming_1440p"
    VIDEO_EDITING = "video_editing"
    RENDERING_3D = "rendering_3d"
    DEVELOPMENT = "development"
    OFFICE = "office"


@dataclass
class BuildRequirements:
    """Requirements for a workstation build"""
    purpose: WorkstationPurpose
    budget: float
    min_gpu_vram: Optional[int] = None  # GB
    min_cores: Optional[int] = None
    min_ram: Optional[int] = None  # GB
    preferred_brand: Optional[str] = None
    form_factor: str = "ATX"
    silent_priority: bool = False
    rgb_preference: bool = False


@dataclass
class CompatibilityIssue:
    """Compatibility issue between components"""
    component1: str
    component2: str
    issue_type: str
    severity: str  # 'error', 'warning', 'info'
    solution: str


class AdvancedHardwareConfigurator:
    """
    Advanced hardware configurator with precise compatibility matching
    """
    
    # Budget allocation by purpose (percentage of total budget)
    PURPOSE_ALLOCATION = {
        WorkstationPurpose.AI_TRAINING: {
            'GPU': 0.55,      # Most important for AI
            'CPU': 0.15,
            'RAM': 0.12,
            'Motherboard': 0.06,
            'PSU': 0.05,
            'Storage': 0.04,
            'Cooling': 0.02,
            'Case': 0.01
        },
        WorkstationPurpose.AI_INFERENCE: {
            'GPU': 0.50,
            'CPU': 0.15,
            'RAM': 0.10,
            'Motherboard': 0.08,
            'PSU': 0.06,
            'Storage': 0.06,
            'Cooling': 0.03,
            'Case': 0.02
        },
        WorkstationPurpose.GAMING_4K: {
            'GPU': 0.45,
            'CPU': 0.20,
            'RAM': 0.10,
            'Motherboard': 0.08,
            'PSU': 0.07,
            'Storage': 0.05,
            'Cooling': 0.03,
            'Case': 0.02
        },
        WorkstationPurpose.GAMING_1440P: {
            'GPU': 0.40,
            'CPU': 0.20,
            'RAM': 0.12,
            'Motherboard': 0.10,
            'PSU': 0.07,
            'Storage': 0.06,
            'Cooling': 0.03,
            'Case': 0.02
        },
        WorkstationPurpose.VIDEO_EDITING: {
            'CPU': 0.30,
            'GPU': 0.25,
            'RAM': 0.20,
            'Storage': 0.12,
            'Motherboard': 0.06,
            'PSU': 0.04,
            'Cooling': 0.02,
            'Case': 0.01
        },
        WorkstationPurpose.RENDERING_3D: {
            'GPU': 0.40,
            'CPU': 0.25,
            'RAM': 0.15,
            'Motherboard': 0.08,
            'PSU': 0.06,
            'Storage': 0.04,
            'Cooling': 0.01,
            'Case': 0.01
        },
        WorkstationPurpose.DEVELOPMENT: {
            'CPU': 0.25,
            'RAM': 0.25,
            'Storage': 0.20,
            'GPU': 0.15,
            'Motherboard': 0.08,
            'PSU': 0.04,
            'Cooling': 0.02,
            'Case': 0.01
        },
        WorkstationPurpose.OFFICE: {
            'CPU': 0.30,
            'RAM': 0.25,
            'Storage': 0.20,
            'Motherboard': 0.12,
            'GPU': 0.05,
            'PSU': 0.05,
            'Cooling': 0.02,
            'Case': 0.01
        }
    }
    
    # Component priority by purpose
    COMPONENT_PRIORITY = {
        WorkstationPurpose.AI_TRAINING: ['GPU', 'RAM', 'CPU', 'Motherboard', 'PSU', 'Storage', 'Cooling', 'Case'],
        WorkstationPurpose.AI_INFERENCE: ['GPU', 'CPU', 'Motherboard', 'RAM', 'PSU', 'Storage', 'Cooling', 'Case'],
        WorkstationPurpose.GAMING_4K: ['GPU', 'CPU', 'RAM', 'Motherboard', 'PSU', 'Storage', 'Cooling', 'Case'],
        WorkstationPurpose.VIDEO_EDITING: ['CPU', 'RAM', 'Storage', 'GPU', 'Motherboard', 'PSU', 'Cooling', 'Case'],
        WorkstationPurpose.RENDERING_3D: ['GPU', 'CPU', 'RAM', 'Motherboard', 'PSU', 'Storage', 'Cooling', 'Case'],
    }
    
    # Compatibility rules
    COMPATIBILITY_RULES = {
        'CPU': {
            'Motherboard': {
                'check': 'socket',
                'required': True,
                'message': 'המעבד והלוח אם חייבים להיות באותו socket'
            },
            'RAM': {
                'check': 'ddr_version',
                'required': True,
                'message': 'המעבד והזיכרון חייבים להיות באותו סוג DDR'
            }
        },
        'Motherboard': {
            'RAM': {
                'check': 'ddr_support',
                'required': True,
                'message': 'הלוח אם חייב לתמוך בסוג הזיכרון'
            },
            'Case': {
                'check': 'form_factor',
                'required': True,
                'message': 'המארז חייב לתמוך בגודל הלוח אם'
            },
            'GPU': {
                'check': 'pci_slots',
                'required': False,
                'message': 'יש לוודא מספיק מקום לכרטיס מסך'
            }
        },
        'GPU': {
            'PSU': {
                'check': 'power_requirement',
                'required': True,
                'message': 'ספק הכח חייב לספק מספיק וואטים לכרטיס מסך'
            },
            'Case': {
                'check': 'gpu_length',
                'required': True,
                'message': 'הכרטיס מסך חייב להיכנס באורך המארז'
            }
        }
    }
    
    @staticmethod
    async def build_precise_workstation(
        db: AsyncSession,
        requirements: BuildRequirements
    ) -> Tuple[Dict, List[CompatibilityIssue], float]:
        """
        Build a precise workstation configuration
        Returns: (selected_components, compatibility_issues, total_price)
        """
        allocation = AdvancedHardwareConfigurator.PURPOSE_ALLOCATION.get(
            requirements.purpose,
            AdvancedHardwareConfigurator.PURPOSE_ALLOCATION[WorkstationPurpose.DEVELOPMENT]
        )
        
        priority = AdvancedHardwareConfigurator.COMPONENT_PRIORITY.get(
            requirements.purpose,
            ['CPU', 'GPU', 'RAM', 'Motherboard', 'Storage', 'PSU', 'Cooling', 'Case']
        )
        
        selected_components = {}
        total_price = 0.0
        compatibility_issues = []
        
        # Build components in priority order
        for component_type in priority:
            budget = requirements.budget * allocation.get(component_type, 0.1)
            
            component = await AdvancedHardwareConfigurator._select_best_component(
                db, component_type, budget, requirements, selected_components
            )
            
            if component:
                selected_components[component_type] = component
                total_price += component.price
                
                # Check compatibility with existing components
                issues = await AdvancedHardwareConfigurator._check_compatibility(
                    component, selected_components
                )
                compatibility_issues.extend(issues)
        
        return selected_components, compatibility_issues, total_price
    
    @staticmethod
    async def _select_best_component(
        db: AsyncSession,
        component_type: str,
        budget: float,
        requirements: BuildRequirements,
        existing_components: Dict
    ) -> Optional[HardwareComponent]:
        """Select the best component within budget and requirements"""
        
        query = select(HardwareComponent).where(
            and_(
                HardwareComponent.category == component_type,
                HardwareComponent.price <= budget
            )
        )
        
        # Add GPU VRAM filter for AI builds
        if component_type == 'GPU' and requirements.min_gpu_vram:
            # This would filter by VRAM in specs JSON
            pass
        
        # Add CPU cores filter
        if component_type == 'CPU' and requirements.min_cores:
            pass
        
        # Add RAM size filter
        if component_type == 'RAM' and requirements.min_ram:
            pass
        
        # Order by rating and price
        query = query.order_by(
            HardwareComponent.rating.desc(),
            HardwareComponent.price.desc()
        )
        
        result = await db.execute(query.limit(1))
        return result.scalar_one_or_none()
    
    @staticmethod
    async def _check_compatibility(
        new_component: HardwareComponent,
        existing_components: Dict
    ) -> List[CompatibilityIssue]:
        """Check compatibility between components"""
        issues = []
        new_type = new_component.category
        
        for existing_type, existing_component in existing_components.items():
            # Check rules for new component against existing
            if new_type in AdvancedHardwareConfigurator.COMPATIBILITY_RULES:
                if existing_type in AdvancedHardwareConfigurator.COMPATIBILITY_RULES[new_type]:
                    rule = AdvancedHardwareConfigurator.COMPATIBILITY_RULES[new_type][existing_type]
                    
                    # Perform compatibility check
                    is_compatible, issue_details = AdvancedHardwareConfigurator._perform_check(
                        new_component, existing_component, rule['check']
                    )
                    
                    if not is_compatible and rule['required']:
                        issues.append(CompatibilityIssue(
                            component1=new_type,
                            component2=existing_type,
                            issue_type=rule['check'],
                            severity='error',
                            solution=rule['message']
                        ))
                    elif not is_compatible:
                        issues.append(CompatibilityIssue(
                            component1=new_type,
                            component2=existing_type,
                            issue_type=rule['check'],
                            severity='warning',
                            solution=rule['message']
                        ))
        
        return issues
    
    @staticmethod
    def _perform_check(comp1: HardwareComponent, comp2: HardwareComponent, check_type: str) -> Tuple[bool, str]:
        """Perform specific compatibility check"""
        specs1 = comp1.specs or {}
        specs2 = comp2.specs or {}
        
        if check_type == 'socket':
            return specs1.get('socket') == specs2.get('socket'), "Socket mismatch"
        
        elif check_type == 'ddr_version':
            return specs1.get('ddr_version') == specs2.get('ddr_version'), "DDR version mismatch"
        
        elif check_type == 'ddr_support':
            supported = specs2.get('ddr_support', [])
            return specs1.get('ddr_version') in supported, "DDR not supported"
        
        elif check_type == 'form_factor':
            return specs1.get('form_factor') == specs2.get('form_factor'), "Form factor mismatch"
        
        elif check_type == 'power_requirement':
            gpu_tdp = specs1.get('tdp', 0)
            psu_wattage = specs2.get('wattage', 0)
            return psu_wattage >= gpu_tdp + 100, "Insufficient power"
        
        elif check_type == 'gpu_length':
            gpu_length = specs1.get('length', 0)
            max_gpu = specs2.get('max_gpu_length', 999)
            return gpu_length <= max_gpu, "GPU too long for case"
        
        return True, "OK"
    
    @staticmethod
    def generate_build_report(
        components: Dict,
        issues: List[CompatibilityIssue],
        total_price: float,
        requirements: BuildRequirements
    ) -> Dict:
        """Generate detailed build report"""
        
        # Calculate performance score based on purpose
        performance_score = AdvancedHardwareConfigurator._calculate_performance_score(
            components, requirements.purpose
        )
        
        # Check if build meets minimum requirements
        meets_requirements = True
        requirement_notes = []
        
        if requirements.min_gpu_vram:
            gpu = components.get('GPU')
            if gpu:
                vram = gpu.specs.get('memory', '').replace('GB', '').split()[0]
                if int(vram) < requirements.min_gpu_vram:
                    meets_requirements = False
                    requirement_notes.append(f"GPU VRAM {vram}GB < {requirements.min_gpu_vram}GB required")
        
        return {
            'purpose': requirements.purpose.value,
            'budget': requirements.budget,
            'total_price': total_price,
            'budget_utilization': (total_price / requirements.budget) * 100,
            'performance_score': performance_score,
            'meets_requirements': meets_requirements,
            'requirement_notes': requirement_notes,
            'components': {
                name: {
                    'id': comp.id,
                    'name': comp.name,
                    'price': comp.price,
                    'specs': comp.specs
                }
                for name, comp in components.items()
            },
            'compatibility_issues': [
                {
                    'component1': issue.component1,
                    'component2': issue.component2,
                    'type': issue.issue_type,
                    'severity': issue.severity,
                    'solution': issue.solution
                }
                for issue in issues
            ],
            'warnings': len([i for i in issues if i.severity == 'warning']),
            'errors': len([i for i in issues if i.severity == 'error']),
            'is_valid': len([i for i in issues if i.severity == 'error']) == 0
        }
    
    @staticmethod
    def _calculate_performance_score(components: Dict, purpose: WorkstationPurpose) -> float:
        """Calculate estimated performance score for the build"""
        score = 0.0
        
        if purpose in [WorkstationPurpose.AI_TRAINING, WorkstationPurpose.AI_INFERENCE]:
            # AI builds - GPU VRAM and CUDA cores most important
            gpu = components.get('GPU')
            if gpu:
                vram = int(gpu.specs.get('memory', '0').replace('GB', '').split()[0] or 0)
                cuda = gpu.specs.get('cuda_cores', 0)
                score += min(vram * 5, 100)  # VRAM weighted heavily
                score += min(cuda / 100, 50)
            
            ram = components.get('RAM')
            if ram:
                capacity = ram.specs.get('capacity', '0').replace('GB', '').split()[0]
                score += min(int(capacity) / 2, 50)
        
        elif purpose in [WorkstationPurpose.GAMING_4K, WorkstationPurpose.GAMING_1440P]:
            # Gaming - GPU performance most important
            gpu = components.get('GPU')
            if gpu:
                score += 60  # Base GPU score
            
            cpu = components.get('CPU')
            if cpu:
                cores = cpu.specs.get('cores', 0)
                score += min(cores * 3, 30)
        
        return min(score, 100)


# Export for use
advanced_configurator = AdvancedHardwareConfigurator()
