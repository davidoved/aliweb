import { useEffect, useState } from 'react'
import Layout from '../components/Layout'
import HeroBanner from '../components/HeroBanner'
import ProductCard from '../components/ProductCard'
import { Sparkles, Star, Cpu, TrendingDown } from 'lucide-react'
import Link from 'next/link'

export default function Home() {
  const [products, setProducts] = useState([])
  const [kosherProducts, setKosherProducts] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Fetch products from API
    const fetchProducts = async () => {
      try {
        // In production, this would fetch from actual API
        // For now using mock data that matches our backend
        const mockProducts = [
          {
            id: 1,
            title: "Digital Shabbat Clock - No Motion Sensor, Constant Display",
            price: 18.99,
            original_price: 29.99,
            rating: 4.7,
            review_count: 4,
            image_url: "https://ae01.alicdn.com/kf/Habc123/shabbat-clock.jpg",
            store_name: "ShabbatEssentials",
            kosher_tags: ["shabbat_clock", "no_sensor"],
            specs: { discount: 37, affiliate_link: "https://s.click.aliexpress.com/e/_DF3kKxJ" },
            ai_summary: { pros: ["מושלם לשבת", "תצוגה ברורה", "אין חיישנים"], sentiment_score: 95 }
          },
          {
            id: 4,
            title: "NVIDIA RTX 5080 24GB Graphics Card - Founders Edition",
            price: 1599.00,
            original_price: 1899.00,
            rating: 4.8,
            review_count: 5,
            image_url: "https://ae01.alicdn.com/kf/Hjkl012/rtx5080.jpg",
            store_name: "TechWorldPro",
            kosher_tags: [],
            specs: { discount: 16, affiliate_link: "https://s.click.aliexpress.com/e/_DkMNQJx" },
            ai_summary: { pros: ["ביצועים מעולים", "24GB VRAM", "מושלם ל-AI"], sentiment_score: 88 }
          },
          {
            id: 7,
            title: "TWS Wireless Earbuds - Bluetooth 5.3, Noise Cancelling",
            price: 45.99,
            original_price: 89.99,
            rating: 4.6,
            review_count: 4,
            image_url: "https://ae01.alicdn.com/kf/Hstu901/wireless-earbuds.jpg",
            store_name: "AudioTechStore",
            kosher_tags: [],
            specs: { discount: 49, affiliate_link: "https://s.click.aliexpress.com/e/_DeeL42b" },
            ai_summary: { pros: ["איכות שמע מעולה", "ANC טוב", "סוללה ארוכה"], sentiment_score: 92 }
          },
          {
            id: 2,
            title: "Shabbat LED Table Lamp - Manual Switch, No Sensors",
            price: 34.50,
            original_price: 45.00,
            rating: 4.6,
            review_count: 3,
            image_url: "https://ae01.alicdn.com/kf/Hdef456/shabbat-lamp.jpg",
            store_name: "HolyHomeStore",
            kosher_tags: ["shabbat_light", "manual_switch"],
            specs: { discount: 23, affiliate_link: "https://s.click.aliexpress.com/e/_DdYvVzR" },
            ai_summary: { pros: ["מושלם לשבת", "אור חמים", "עיצוב יפה"], sentiment_score: 90 }
          },
        ]

        setProducts(mockProducts)
        setKosherProducts(mockProducts.filter(p => p.kosher_tags?.length > 0))
        setLoading(false)
      } catch (error) {
        console.error('Error fetching products:', error)
        setLoading(false)
      }
    }

    fetchProducts()
  }, [])

  return (
    <Layout>
      <HeroBanner />

      {/* Main Content */}
      <div className="container mx-auto px-4 py-8">
        
        {/* Categories Section */}
        <section className="mb-12">
          <h2 className="text-2xl font-bold mb-6">קטגוריות מובילות</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <Link href="/kosher" className="bg-gradient-to-br from-kosher-blue to-blue-800 text-white p-6 rounded-lg hover:shadow-lg transition group">
              <Star className="w-10 h-10 mb-3 text-kosher-gold" />
              <h3 className="font-bold text-lg">טכנולוגיה כשרה</h3>
              <p className="text-sm text-blue-200 mt-2">שעוני שבת, מנורות, וגאדג'טים</p>
              <span className="inline-block mt-3 text-kosher-gold group-hover:translate-x-1 transition">→</span>
            </Link>

            <Link href="/workstation-builder" className="bg-gradient-to-br from-gray-800 to-gray-900 text-white p-6 rounded-lg hover:shadow-lg transition group">
              <Cpu className="w-10 h-10 mb-3 text-amazon-orange" />
              <h3 className="font-bold text-lg">חומרה למחשבים</h3>
              <p className="text-sm text-gray-300 mt-2">RTX 5080, מעבדים, זיכרון</p>
              <span className="inline-block mt-3 text-amazon-orange group-hover:translate-x-1 transition">→</span>
            </Link>

            <Link href="/deals" className="bg-gradient-to-br from-red-700 to-red-900 text-white p-6 rounded-lg hover:shadow-lg transition group">
              <TrendingDown className="w-10 h-10 mb-3 text-yellow-300" />
              <h3 className="font-bold text-lg">מבצעים חמים</h3>
              <p className="text-sm text-red-200 mt-2">עד 70% הנחה</p>
              <span className="inline-block mt-3 text-yellow-300 group-hover:translate-x-1 transition">→</span>
            </Link>

            <Link href="/reviews" className="bg-gradient-to-br from-blue-600 to-blue-800 text-white p-6 rounded-lg hover:shadow-lg transition group">
              <Sparkles className="w-10 h-10 mb-3 text-cyan-300" />
              <h3 className="font-bold text-lg">ביקורות AI</h3>
              <p className="text-sm text-blue-200 mt-2">סיכום חכם של ביקורות</p>
              <span className="inline-block mt-3 text-cyan-300 group-hover:translate-x-1 transition">→</span>
            </Link>
          </div>
        </section>

        {/* AI Featured Products */}
        <section className="mb-12">
          <div className="flex items-center gap-2 mb-6">
            <Sparkles className="w-6 h-6 text-amazon-blue" />
            <h2 className="text-2xl font-bold">מומלצי AI - מוצרים עם דירוג גבוה</h2>
          </div>
          
          {loading ? (
            <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
              {[...Array(4)].map((_, i) => (
                <div key={i} className="bg-white rounded-lg h-80 loading-shimmer" />
              ))}
            </div>
          ) : (
            <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
              {products.slice(0, 4).map(product => (
                <ProductCard key={product.id} product={product} showAIBadge={true} />
              ))}
            </div>
          )}
        </section>

        {/* Kosher Section */}
        <section className="mb-12">
          <div className="bg-gradient-to-r from-kosher-blue to-blue-900 rounded-xl p-8 text-white mb-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <Star className="w-6 h-6 text-kosher-gold" />
                  <h2 className="text-2xl font-bold">טכנולוגיה כשרה</h2>
                </div>
                <p className="text-blue-200">מוצרים מותאמים לשומרי מצוות - שעוני שבת, מנורות, וגאדג'טים</p>
              </div>
              <Link 
                href="/kosher" 
                className="bg-kosher-gold text-kosher-blue px-6 py-3 rounded-lg font-bold hover:bg-yellow-400 transition"
              >
                צפה בכל המוצרים
              </Link>
            </div>
          </div>

          <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
            {kosherProducts.map(product => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        </section>

        {/* Hardware Section */}
        <section className="mb-12">
          <div className="flex items-center gap-2 mb-6">
            <Cpu className="w-6 h-6 text-gray-700" />
            <h2 className="text-2xl font-bold">חומרה ומחשבים</h2>
            <Link href="/workstation-builder" className="text-amazon-blue hover:underline text-sm mr-auto">
              בנה תחנת עבודה ←
            </Link>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
            {products.filter(p => !p.kosher_tags?.length).slice(0, 4).map(product => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        </section>

        {/* Features Banner */}
        <section className="bg-white rounded-xl shadow-card p-8 mb-12">
          <h2 className="text-2xl font-bold text-center mb-8">למה Ali Smart Finder?</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="bg-blue-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                <Sparkles className="w-8 h-8 text-blue-600" />
              </div>
              <h3 className="font-bold text-lg mb-2">סיכום AI חכם</h3>
              <p className="text-gray-600">קבל סיכום של 3 סיבות לקנות ו-3 סיבות לוותר מבוסס ניתוח אלפי ביקורות</p>
            </div>
            <div className="text-center">
              <div className="bg-green-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                <TrendingDown className="w-8 h-8 text-green-600" />
              </div>
              <h3 className="font-bold text-lg mb-2">מעקב מחירים</h3>
              <p className="text-gray-600">עקוב אחר היסטוריית מחירים וקבל התראות כשמוצר מגיע למחיר הכי נמוך אי פעם</p>
            </div>
            <div className="text-center">
              <div className="bg-purple-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                <Cpu className="w-8 h-8 text-purple-600" />
              </div>
              <h3 className="font-bold text-lg mb-2">בניית מחשבים</h3>
              <p className="text-gray-600">בנה תחנת עבודה ל-AI או גיימינג עם בדיקת תאימות אוטומטית בין רכיבים</p>
            </div>
          </div>
        </section>
      </div>
    </Layout>
  )
}
