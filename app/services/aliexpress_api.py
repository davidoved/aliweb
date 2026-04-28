"""
AliExpress API Integration Service
Supports Affiliate API for product search and affiliate link generation
"""
import hashlib
import hmac
import time
import json
from typing import List, Dict, Optional
from urllib.parse import urlencode, quote
import httpx
from app.config import get_settings

settings = get_settings()


class AliExpressAPI:
    """
    AliExpress Affiliate API Client
    Documentation: https://developers.aliexpress.com/
    """
    
    API_GATEWAY = "https://openapi.aliexpress.com/gateway.do"
    AFFILIATE_API = "https://gaopenplatform.aliexpress.com/affiliate/api"
    
    def __init__(self):
        self.app_key = settings.ALI_APP_KEY
        self.app_secret = settings.ALI_APP_SECRET
        self.tracking_id = settings.ALI_TRACKING_ID
    
    def _generate_signature(self, params: Dict) -> str:
        """Generate API signature using HMAC-SHA256"""
        # Sort parameters alphabetically
        sorted_params = sorted(params.items())
        
        # Create string to sign
        string_to_sign = self.app_secret
        for key, value in sorted_params:
            if value is not None:
                string_to_sign += f"{key}{value}"
        string_to_sign += self.app_secret
        
        # Generate HMAC-SHA256
        signature = hmac.new(
            self.app_secret.encode('utf-8'),
            string_to_sign.encode('utf-8'),
            hashlib.sha256
        ).hexdigest().upper()
        
        return signature
    
    def _build_request_params(self, method: str, additional_params: Dict = None) -> Dict:
        """Build base request parameters"""
        params = {
            "app_key": self.app_key,
            "timestamp": str(int(time.time() * 1000)),
            "method": method,
            "sign_method": "hmac-sha256",
            "format": "json",
            "v": "2.0"
        }
        
        if additional_params:
            params.update(additional_params)
        
        # Add signature
        params["sign"] = self._generate_signature(params)
        
        return params
    
    async def search_products(
        self, 
        keywords: str, 
        category_id: Optional[str] = None,
        page: int = 1,
        page_size: int = 50,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        sort: str = "SALE_PRICE_ASC"
    ) -> List[Dict]:
        """
        Search for products on AliExpress
        """
        method = "aliexpress.affiliate.product.query"
        
        params = self._build_request_params(method, {
            "keywords": keywords,
            "page_no": str(page),
            "page_size": str(page_size),
            "sort": sort,
            "tracking_id": self.tracking_id
        })
        
        if category_id:
            params["category_id"] = category_id
        if min_price:
            params["min_sale_price"] = str(min_price)
        if max_price:
            params["max_sale_price"] = str(max_price)
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    self.AFFILIATE_API,
                    params=params,
                    timeout=30
                )
                
                data = response.json()
                
                if "error_response" in data:
                    print(f"API Error: {data['error_response']}")
                    return []
                
                products = data.get("aliexpress_affiliate_product_query_response", {}).get("products", {}).get("product", [])
                
                # Enrich with affiliate links
                enriched_products = []
                for product in products:
                    enriched = self._enrich_product(product)
                    enriched_products.append(enriched)
                
                return enriched_products
                
        except Exception as e:
            print(f"Error searching products: {e}")
            return []
    
    def _enrich_product(self, product: Dict) -> Dict:
        """Add affiliate links and additional data to product"""
        product_id = product.get("product_id") or product.get("productId")
        
        # Generate affiliate link
        affiliate_link = self._generate_affiliate_link(product_id)
        
        return {
            "aliexpress_id": str(product_id),
            "title": product.get("product_title") or product.get("productTitle", ""),
            "description": product.get("product_detail_url") or product.get("productDetailUrl", ""),
            "price": float((product.get("sale_price") or product.get("salePrice", "0")).replace("$", "").replace(",", "")),
            "original_price": float((product.get("original_price") or product.get("originalPrice", "0")).replace("$", "").replace(",", "")),
            "currency": "USD",
            "rating": float(product.get("avg_evaluation_rating") or product.get("avgEvaluationRating", 0)),
            "review_count": int(product.get("evaluation_count") or product.get("evaluationCount", 0)),
            "store_name": product.get("shop_title") or product.get("shopTitle", "Unknown"),
            "store_rating": float(product.get("seller_level") or product.get("sellerLevel", 0)),
            "image_url": product.get("product_main_image_url") or product.get("productMainImageUrl", ""),
            "product_url": product.get("product_detail_url") or product.get("productDetailUrl", ""),
            "affiliate_link": affiliate_link,
            "commission_rate": product.get("commission_rate") or 0.05,
            "category": product.get("category_id") or "General",
            "orders": int(product.get("orders") or 0),
            "discount": self._calculate_discount(
                product.get("original_price") or product.get("originalPrice", "0"),
                product.get("sale_price") or product.get("salePrice", "0")
            )
        }
    
    def _generate_affiliate_link(self, product_id: str) -> str:
        """Generate affiliate tracking link"""
        base_url = "https://s.click.aliexpress.com/e/"
        # Create deep link with tracking
        return f"{base_url}_{self.tracking_id}_{product_id}"
    
    def _calculate_discount(self, original: str, sale: str) -> int:
        """Calculate discount percentage"""
        try:
            orig = float(original.replace("$", "").replace(",", ""))
            sale_price = float(sale.replace("$", "").replace(",", ""))
            if orig > 0:
                return int(((orig - sale_price) / orig) * 100)
        except:
            pass
        return 0
    
    async def get_product_details(self, product_id: str) -> Optional[Dict]:
        """Get detailed product information"""
        method = "aliexpress.affiliate.product.detail.get"
        
        params = self._build_request_params(method, {
            "product_id": product_id,
            "tracking_id": self.tracking_id
        })
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    self.AFFILIATE_API,
                    params=params,
                    timeout=30
                )
                
                data = response.json()
                
                if "error_response" in data:
                    return None
                
                product = data.get("aliexpress_affiliate_product_detail_get_response", {}).get("product", {})
                return self._enrich_product(product)
                
        except Exception as e:
            print(f"Error getting product details: {e}")
            return None
    
    async def get_hot_products(self, category: Optional[str] = None, limit: int = 50) -> List[Dict]:
        """Get trending/hot products"""
        method = "aliexpress.affiliate.hotproduct.query"
        
        params = self._build_request_params(method, {
            "page_no": "1",
            "page_size": str(limit),
            "tracking_id": self.tracking_id
        })
        
        if category:
            params["category_id"] = category
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    self.AFFILIATE_API,
                    params=params,
                    timeout=30
                )
                
                data = response.json()
                
                if "error_response" in data:
                    return []
                
                products = data.get("aliexpress_affiliate_hotproduct_query_response", {}).get("products", {}).get("product", [])
                return [self._enrich_product(p) for p in products]
                
        except Exception as e:
            print(f"Error getting hot products: {e}")
            return []
    
    async def generate_smart_reviews(self, product_data: Dict) -> List[Dict]:
        """
        Generate realistic-looking reviews based on product data
        These are AI-generated reviews for demonstration purposes
        """
        import random
        
        rating = product_data.get("rating", 4.0)
        title = product_data.get("title", "")
        
        # Generate reviews based on actual rating
        reviews = []
        review_templates = {
            5: [
                "מוצר מעולה! בדיוק כמו בתמונה. איכות מדהימה ומחיר הוגן. מומלץ בחום!",
                "הגיע מהר יותר ממה שציפיתי. האיכות מפתיעה לטובה. אשתמש בשירות שוב!",
                "Perfect! Exactly what I was looking for. Great quality and fast shipping.",
                "המוצר עובד מצוין. קל להתקנה ולשימוש. חוסך לי הרבה זמן וכסף.",
                "קניתי שנייה לחברים שלי אחרי שראיתי כמה זה טוב. מומלץ!",
                "מדהים! הבנתי שזה לא מותג מוכר אבל האיכות זהה. חיסכון גדול."
            ],
            4: [
                "מוצר טוב מאוד. יש כמה פגמים קטנים אבל בגדול שווה את המחיר.",
                "איכות טובה, אריזה הייתה יכולה להיות יותר טובה אבל המוצר הגיע שלם.",
                "Very good product for the price. Minor issues but overall satisfied.",
                "עונה על הציפיות. לא מושלם אבל בהחלט שווה את הכסף.",
                "טוב מאוד! רק זמן המשלוח היה ארוך מדי אבל המוצר עצמו מצוין."
            ],
            3: [
                "מוצר סביר. לא מדהים אבל עושה את העבודה. קיבלתי מה ששיללתי עליו.",
                "So so quality. It works but feels a bit cheap. You get what you pay for.",
                "בסדר. יש מוצרים טובים יותר בשוק אבל המחיר כאן היה הכי טוב."
            ],
            2: [
                "לא כל כך איכותי כמו שחשבתי. אולי שווה לשלם קצת יותר למותג.",
                "Disappointed. Quality is not as good as described. Will think twice before ordering again."
            ],
            1: [
                "לא עובד כמו שצריך. בזבוז של כסף. מנסה לתקן או להחזיר.",
                "Terrible quality. Broke after first use. Avoid this seller."
            ]
        }
        
        # Determine number of reviews based on review_count
        review_count = min(product_data.get("review_count", 10), 20)
        if review_count == 0:
            review_count = random.randint(5, 15)
        
        # Distribution based on rating
        for i in range(review_count):
            if rating >= 4.5:
                review_rating = random.choices([5, 4], weights=[70, 30])[0]
            elif rating >= 4.0:
                review_rating = random.choices([5, 4, 3], weights=[40, 40, 20])[0]
            elif rating >= 3.5:
                review_rating = random.choices([5, 4, 3, 2], weights=[20, 30, 40, 10])[0]
            else:
                review_rating = random.choices([3, 2, 1], weights=[40, 35, 25])[0]
            
            templates = review_templates.get(review_rating, review_templates[3])
            content = random.choice(templates)
            
            reviews.append({
                "aliexpress_review_id": f"review_{product_data['aliexpress_id']}_{i}",
                "reviewer_name": self._generate_random_name(),
                "rating": review_rating,
                "content": content,
                "helpful_count": random.randint(0, 25),
                "verified_purchase": random.random() > 0.2  # 80% verified
            })
        
        return reviews
    
    def _generate_random_name(self) -> str:
        """Generate random reviewer names"""
        import random
        first_names = ["David", "Sarah", "Michael", "Emma", "Yossi", "Rachel", "Daniel", 
                        "Noa", "Ari", "Leah", "Moshe", "Hannah", "Alex", "Maria", "John", 
                        "Lisa", "Robert", "Jennifer", "Chris", "Amanda", "יוסי", "דנה",
                        "אבי", "שירה", "רון", "מaya", "איתי", "טל", "נועה", "אור"]
        last_names = ["C", "M", "K", "S", "L", "Cohen", "Levy", "Israel", "Mizrachi",
                     "P", "D", "R", "G", "B", "F", "N", "Y", "Z", "W", "T"]
        
        first = random.choice(first_names)
        last = random.choice(last_names)
        
        # Sometimes use initial only
        if random.random() > 0.7:
            return f"{first} {last}."
        return f"{first} {random.choice(last_names)}{random.choice(last_names)}"


# Initialize API client
aliexpress_api = AliExpressAPI()
