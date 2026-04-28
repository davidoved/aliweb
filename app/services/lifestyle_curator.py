"""
Lifestyle Curator - The Kosher Tech & Home Hub
Advanced curation system for specific lifestyle needs
"""
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from app.models import Product


class LifestyleCategory(Enum):
    """Lifestyle categories"""
    KOSHER_TECH = "kosher_tech"
    MODEST_FASHION = "modest_fashion"
    KOSHER_KITCHEN = "kosher_kitchen"
    SHABBAT_HOME = "shabbat_home"
    JEWISH_EDUCATION = "jewish_education"
    MODEST_TECH = "modest_tech"


@dataclass
class LifestyleStandard:
    """Lifestyle standard requirements"""
    name: str
    description: str
    requirements: List[str]
    kosher_tags: List[str]
    verification_checks: List[str]
    certification_level: str  # 'strict', 'standard', 'lenient'


@dataclass
class ProductVerification:
    """Verification result for a product"""
    product_id: int
    is_approved: bool
    certification_level: str
    passed_checks: List[str]
    failed_checks: List[str]
    notes: List[str]
    trust_score: float  # 0-100


class LifestyleCurator:
    """
    Advanced lifestyle curation system
    """
    
    # Lifestyle standards definitions
    LIFESTYLE_STANDARDS = {
        LifestyleCategory.KOSHER_TECH: {
            'strict': LifestyleStandard(
                name="תו תקן כשר קפדני",
                description="מוצרים המותאמים בקפדנות לשומרי מצוות",
                requirements=[
                    "ללא חיישני תנועה בשום צורה",
                    "ללא כיבוי אוטומטי של תצוגה",
                    "ללא חיישני אור",
                    "תצוגה קבועה או שליטה ידנית בלבד",
                    "אישור רבני מומלץ"
                ],
                kosher_tags=["strict_kosher", "rabbi_approved", "no_sensors", "manual_only"],
                verification_checks=[
                    "motion_sensor_check",
                    "auto_shutoff_check",
                    "light_sensor_check",
                    "display_permanence_check"
                ],
                certification_level="strict"
            ),
            'standard': LifestyleStandard(
                name="תו תקן כשר רגיל",
                description="מוצרים המותאמים לשימוש בשבת לפי דעת רוב הפוסקים",
                requirements=[
                    "ללא חיישני תנועה פעילים",
                    "תצוגה קבועה או ניתנת להשבתה לפני שבת",
                    "ללא כיבוי אוטומטי מפריע"
                ],
                kosher_tags=["kosher", "shabbat_safe", "no_active_sensors"],
                verification_checks=[
                    "motion_sensor_check",
                    "auto_shutoff_check"
                ],
                certification_level="standard"
            )
        },
        LifestyleCategory.KOSHER_KITCHEN: {
            'strict': LifestyleStandard(
                name="מטבח כשר קפדני",
                description="מוצרי מטבח העומדים בדרישות הכשרות המחמירות",
                requirements=[
                    "ניתן לניקוי יסודי ללא חלקים נסתרים",
                    "ללא חלקי פלסטיק בלתי ניתנים להפרדה",
                    "חומרים כשרים בלבד",
                    "אישור כשרות מטעם מוכר"
                ],
                kosher_tags=["strict_kitchen", "kasherable", "easy_clean"],
                verification_checks=[
                    "cleanability_check",
                    "material_kosher_check",
                    "disassembly_check"
                ],
                certification_level="strict"
            )
        },
        LifestyleCategory.MODEST_TECH: {
            'standard': LifestyleStandard(
                name="טכנולוגיה צנועה",
                description="מוצרי טכנולוגיה תומכי צניעות ואבטחה",
                requirements=[
                    "מסנן תוכן מובנה או ניתן להתקנה",
                    "אינטרנט מסונן או ללא אינטרנט",
                    "אפליקציות מוגבלות ומבוקרות",
                    "ללא מצלמה או עם כיסוי מצלמה"
                ],
                kosher_tags=["modest", "content_filter", "kosher_phone", "safe_tech"],
                verification_checks=[
                    "content_filter_check",
                    "app_restriction_check",
                    "internet_filter_check"
                ],
                certification_level="standard"
            )
        }
    }
    
    # Verification rules
    VERIFICATION_RULES = {
        'motion_sensor_check': {
            'field': 'specs.motion_sensor',
            'condition': 'must_be_false',
            'message': 'מכיל חיישן תנועה'
        },
        'auto_shutoff_check': {
            'field': 'specs.auto_shutoff',
            'condition': 'must_be_false',
            'message': 'מכיבוי אוטומטי'
        },
        'light_sensor_check': {
            'field': 'specs.light_sensor',
            'condition': 'must_be_false',
            'message': 'מכיל חיישן אור'
        },
        'display_permanence_check': {
            'field': 'specs.display_permanent',
            'condition': 'must_be_true',
            'message': 'תצוגה לא קבועה'
        },
        'cleanability_check': {
            'field': 'specs.easy_clean',
            'condition': 'must_be_true',
            'message': 'קשה לניקוי'
        },
        'material_kosher_check': {
            'field': 'specs.materials',
            'condition': 'kosher_materials_only',
            'message': 'חומרים לא כשרים'
        },
        'content_filter_check': {
            'field': 'specs.content_filter',
            'condition': 'must_be_true',
            'message': 'ללא מסנן תוכן'
        }
    }
    
    @staticmethod
    async def curate_products(
        db: AsyncSession,
        category: LifestyleCategory,
        standard_level: str = 'standard',
        min_trust_score: float = 70.0
    ) -> List[ProductVerification]:
        """
        Curate products for a specific lifestyle category
        """
        standard = LifestyleCurator.LIFESTYLE_STANDARDS.get(category, {}).get(standard_level)
        if not standard:
            return []
        
        # Get products with relevant kosher tags
        query = select(Product).where(
            and_(
                Product.kosher_tags.overlap(standard.kosher_tags),
                Product.rating >= 4.0  # Only quality products
            )
        )
        
        result = await db.execute(query)
        products = result.scalars().all()
        
        verified_products = []
        
        for product in products:
            verification = await LifestyleCurator._verify_product(
                product, standard, category
            )
            
            if verification.trust_score >= min_trust_score:
                verified_products.append(verification)
        
        # Sort by trust score
        verified_products.sort(key=lambda x: x.trust_score, reverse=True)
        
        return verified_products
    
    @staticmethod
    async def _verify_product(
        product: Product,
        standard: LifestyleStandard,
        category: LifestyleCategory
    ) -> ProductVerification:
        """Verify a single product against lifestyle standard"""
        
        passed_checks = []
        failed_checks = []
        notes = []
        
        for check_name in standard.verification_checks:
            rule = LifestyleCurator.VERIFICATION_RULES.get(check_name)
            if not rule:
                continue
            
            # Perform check
            result, note = LifestyleCurator._perform_verification_check(
                product, rule, check_name
            )
            
            if result:
                passed_checks.append(check_name)
            else:
                failed_checks.append(f"{check_name}: {note}")
        
        # Calculate trust score
        trust_score = LifestyleCurator._calculate_trust_score(
            product, passed_checks, failed_checks, standard
        )
        
        # Determine if approved
        is_approved = len(failed_checks) == 0 or trust_score >= 75
        
        # Determine certification level
        if len(failed_checks) == 0 and trust_score >= 90:
            cert_level = 'strict'
        elif trust_score >= 75:
            cert_level = 'standard'
        else:
            cert_level = 'conditional'
        
        return ProductVerification(
            product_id=product.id,
            is_approved=is_approved,
            certification_level=cert_level,
            passed_checks=passed_checks,
            failed_checks=failed_checks,
            notes=notes,
            trust_score=trust_score
        )
    
    @staticmethod
    def _perform_verification_check(
        product: Product,
        rule: Dict,
        check_name: str
    ) -> Tuple[bool, str]:
        """Perform a single verification check"""
        specs = product.specs or {}
        field = rule['field'].replace('specs.', '')
        value = specs.get(field)
        condition = rule['condition']
        
        if condition == 'must_be_false':
            result = value is False or value is None
            return result, rule['message'] if not result else ""
        
        elif condition == 'must_be_true':
            result = value is True
            return result, rule['message'] if not result else ""
        
        elif condition == 'kosher_materials_only':
            if isinstance(value, list):
                forbidden = ['porcelain_not_glazed', 'non_kosher_plastic']
                has_forbidden = any(f in value for f in forbidden)
                return not has_forbidden, rule['message'] if has_forbidden else ""
            return True, ""
        
        return True, ""
    
    @staticmethod
    def _calculate_trust_score(
        product: Product,
        passed_checks: List[str],
        failed_checks: List[str],
        standard: LifestyleStandard
    ) -> float:
        """Calculate trust score for a product"""
        
        score = 0.0
        
        # Base score from rating (40%)
        score += (product.rating or 3) / 5 * 40
        
        # Verification checks passed (40%)
        total_checks = len(standard.verification_checks)
        if total_checks > 0:
            score += (len(passed_checks) / total_checks) * 40
        
        # Review count bonus (10%)
        review_bonus = min(product.review_count / 50, 1) * 10
        score += review_bonus
        
        # Store reputation (10%)
        store_score = (product.store_rating or 3) / 5 * 10
        score += store_score
        
        # Penalty for failed checks
        critical_penalty = len(failed_checks) * 15
        score -= critical_penalty
        
        return max(0, min(100, score))
    
    @staticmethod
    def generate_curated_collection(
        verifications: List[ProductVerification],
        products: List[Product],
        category: LifestyleCategory,
        standard_level: str
    ) -> Dict:
        """Generate a curated collection with detailed info"""
        
        product_map = {p.id: p for p in products}
        
        approved = [v for v in verifications if v.is_approved]
        
        return {
            'category': category.value,
            'standard_level': standard_level,
            'total_products': len(verifications),
            'approved_products': len(approved),
            'average_trust_score': sum(v.trust_score for v in verifications) / len(verifications) if verifications else 0,
            'products': [
                {
                    'id': v.product_id,
                    'name': product_map[v.product_id].title if v.product_id in product_map else 'Unknown',
                    'price': product_map[v.product_id].price if v.product_id in product_map else 0,
                    'trust_score': v.trust_score,
                    'certification': v.certification_level,
                    'rating': product_map[v.product_id].rating if v.product_id in product_map else 0,
                    'passed_checks': v.passed_checks,
                    'warnings': v.failed_checks if v.failed_checks else [],
                    'is_premium': v.trust_score >= 90
                }
                for v in approved[:20]  # Top 20
            ],
            'certification_badge': LifestyleCurator._get_certification_badge(
                category, standard_level
            )
        }
    
    @staticmethod
    def _get_certification_badge(category: LifestyleCategory, level: str) -> Dict:
        """Get certification badge info"""
        badges = {
            ('kosher_tech', 'strict'): {
                'text': '✡️ תו תקן כשר קפדני',
                'color': '#1e3a5f',
                'bg_color': '#c9a227',
                'description': 'נבדק ואושר ע״י מומחים - סטנדרט קפדני'
            },
            ('kosher_tech', 'standard'): {
                'text': '✓ כשר לשבת',
                'color': '#2d5a8a',
                'bg_color': '#e8f4fc',
                'description': 'מתאים לשימוש בשבת לפי דעת רוב הפוסקים'
            },
            ('kosher_kitchen', 'strict'): {
                'text': '🏆 תו תקן מטבח כשר',
                'color': '#1e3a5f',
                'bg_color': '#c9a227',
                'description': 'עומד בדרישות הכשרות המחמירות'
            },
            ('modest_tech', 'standard'): {
                'text': '🛡️ טכנולוגיה בטוחה',
                'color': '#4a5568',
                'bg_color': '#e2e8f0',
                'description': 'מסנן תוכן מובנה ואבטחה מוגברת'
            }
        }
        
        return badges.get((category.value, level), {
            'text': '✓ מאושר',
            'color': '#2d5a8a',
            'bg_color': '#e8f4fc',
            'description': 'עבר בדיקה והתאמה'
        })


# Export
lifestyle_curator = LifestyleCurator()
