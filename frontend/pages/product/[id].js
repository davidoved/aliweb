import { useRouter } from 'next/router'
import { useEffect, useState } from 'react'
import Layout from '../../components/Layout'
import AISummary from '../../components/AISummary'
import { Star, ExternalLink, Check, TrendingDown, Shield, Store, Clock } from 'lucide-react'
import Link from 'next/link'

export default function ProductPage() {
  const router = useRouter()
  const { id } = router.query
  const [product, setProduct] = useState(null)
  const [aiSummary, setAiSummary] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (!id) return

    // Mock data - in production fetch from API
    const mockProducts = {
      1: {
        id: 1,
        title: "Digital Shabbat Clock - No Motion Sensor, Constant Display",
        description: "Perfect digital clock for Shabbat use. No motion sensors that could cause issues. Clear LED display that stays on constantly. Features alarm settings, temperature display, and backup battery.",
        price: 18.99,
        original_price: 29.99,
        rating: 4.7,
        review_count: 4,
        image_url: "https://ae01.alicdn.com/kf/Habc123/shabbat-clock.jpg",
        store_name: "ShabbatEssentials",
        store_rating: 4.8,
        kosher_tags: ["shabbat_clock", "no_sensor", "constant_display"],
        specs: {
          discount: 37,
          affiliate_link: "https://s.click.aliexpress.com/e/_DF3kKxJ",
          orders: 1250,
          motion_sensor: false,
          auto_shutoff: false,
          display_type: "LED",
          power: "Battery + Adapter",
          dimensions: "15cm x 8cm x 3cm"
        }
      },
      4: {
        id: 4,
        title: "NVIDIA RTX 5080 24GB Graphics Card - Founders Edition",
        description: "Ultimate GPU for AI training and high-end gaming. 24GB GDDR7 memory with latest architecture. Perfect for LLM training, 3D rendering, and 4K gaming.",
        price: 1599.00,
        original_price: 1899.00,
        rating: 4.8,
        review_count: 5,
        image_url: "https://ae01.alicdn.com/kf/Hjkl012/rtx5080.jpg",
        store_name: "TechWorldPro",
        store_rating: 4.9,
        kosher_tags: [],
        specs: {
          discount: 16,
          affiliate_link: "https://s.click.aliexpress.com/e/_DkMNQJx",
          orders: 342,
          memory: "24GB GDDR7",
          tdp: 450,
          cuda_cores: 18432,
          boost_clock: "2.8GHz",
          pci: "5.0"
        }
      }
    }

    const mockAISummaries = {
      1: {
        pros: ["מושלם לשבת - אין חיישני תנועה", "תצוגה ברורה ונעימה", "קל לתפעול ולהגדרה"],
        cons: ["לא תומך בהגדרות מורכבות", "חייב חיבור לחשמל או סוללות", "לא מעוצב כמו שעונים יקרים"],
        sentiment_score: 95,
        key_themes: ["איכות", "שבת", "שימושיות"],
        total_reviews: 4
      },
      4: {
        pros: ["ביצועים מעולים ל-AI", "24GB VRAM מספיק לכל מודל", "קירור יעיל ושקט"],
        cons: ["מחיר גבוה מאוד", "צורך בספק כח חזק", "לא נחוץ למשתמשים רגילים"],
        sentiment_score: 88,
        key_themes: ["ביצועים", "AI", "גיימינג"],
        total_reviews: 5
      }
    }

    setProduct(mockProducts[id] || mockProducts[1])
    setAiSummary(mockAISummaries[id] || mockAISummaries[1])
    setLoading(false)
  }, [id])

  if (loading || !product) {
    return (
      <Layout>
        <div className="container mx-auto px-4 py-8">
          <div className="animate-pulse">
            <div className="h-96 bg-gray-200 rounded-lg mb-4" />
            <div className="h-8 bg-gray-200 rounded w-3/4 mb-4" />
            <div className="h-4 bg-gray-200 rounded w-1/2" />
          </div>
        </div>
      </Layout>
    )
  }

  const isKosher = product.kosher_tags?.length > 0
  const discount = product.specs?.discount || 0

  return (
    <Layout>
      <div className="container mx-auto px-4 py-8">
        {/* Breadcrumb */}
        <nav className="text-sm text-gray-500 mb-4">
          <Link href="/" className="hover:text-amazon-blue">דף הבית</Link>
          <span className="mx-2">/</span>
          <Link href={`/category/${product.category}`} className="hover:text-amazon-blue">
            {product.category === 'kosher_tech' ? 'טכנולוגיה כשרה' : 'חומרה'}
          </Link>
          <span className="mx-2">/</span>
          <span className="text-gray-800">{product.title}</span>
        </nav>

        <div className="grid md:grid-cols-2 gap-8 mb-8">
          {/* Left - Image */}
          <div className="bg-white rounded-lg p-8">
            <div className="aspect-square relative">
              <img
                src={product.image_url}
                alt={product.title}
                className="w-full h-full object-contain"
              />
              
              {/* Badges */}
              <div className="absolute top-0 left-0 flex flex-col gap-2">
                {discount > 0 && (
                  <span className="discount-badge text-lg">-{discount}%</span>
                )}
                {isKosher && (
                  <span className="kosher-badge text-base">
                    <Check className="w-4 h-4" />
                    מאושר לשבת
                  </span>
                )}
              </div>
            </div>
          </div>

          {/* Right - Info */}
          <div className="space-y-6">
            {/* Title */}
            <div>
              <h1 className="text-2xl font-bold text-gray-900 mb-2">{product.title}</h1>
              <div className="flex items-center gap-4 text-sm">
                <div className="flex items-center">
                  {[...Array(5)].map((_, i) => (
                    <Star
                      key={i}
                      className={`w-5 h-5 ${
                        i < Math.floor(product.rating)
                          ? 'star-filled fill-current'
                          : 'star-empty'
                      }`}
                    />
                  ))}
                  <span className="mr-2 text-amazon-blue hover:underline cursor-pointer">
                    {product.rating} ({product.review_count} ביקורות)
                  </span>
                </div>
                <span className="text-gray-400">|</span>
                <span className="text-gray-600">{product.specs?.orders || 1000}+ קניות</span>
              </div>
            </div>

            {/* Kosher Info */}
            {isKosher && (
              <div className="bg-blue-50 border-r-4 border-kosher-blue p-4 rounded">
                <div className="flex items-center gap-2 mb-2">
                  <Check className="w-5 h-5 text-green-600" />
                  <span className="font-bold text-kosher-blue">מוצר כשר לשבת</span>
                </div>
                <ul className="text-sm text-gray-700 space-y-1">
                  <li>✓ ללא חיישני תנועה</li>
                  <li>✓ תצוגה קבועה</li>
                  <li>✓ מתאים לשימוש בשבת</li>
                </ul>
              </div>
            )}

            {/* Price */}
            <div className="border-t border-b border-gray-200 py-4">
              <div className="flex items-baseline gap-3">
                <span className="text-3xl font-bold text-red-700">${product.price}</span>
                {product.original_price && (
                  <>
                    <span className="text-lg text-gray-500 line-through">${product.original_price}</span>
                    <span className="text-green-700 font-medium">חיסכון של ${(product.original_price - product.price).toFixed(2)}</span>
                  </>
                )}
              </div>
              <p className="text-sm text-gray-600 mt-2">
                <TrendingDown className="w-4 h-4 inline ml-1" />
                מחיר הכי נמוך ב-90 הימים האחרונים
              </p>
            </div>

            {/* Shipping */}
            <div className="space-y-2">
              <p className="flex items-center gap-2 text-green-700">
                <Check className="w-5 h-5" />
                משלוח חינם לישראל
              </p>
              <p className="flex items-center gap-2 text-gray-600">
                <Clock className="w-5 h-5" />
                זמן אספקה משוער: 12-20 ימים
              </p>
            </div>

            {/* Seller */}
            <div className="flex items-center gap-4 p-4 bg-gray-50 rounded">
              <Store className="w-10 h-10 text-gray-400" />
              <div>
                <p className="font-medium">{product.store_name}</p>
                <div className="flex items-center gap-2 text-sm">
                  <div className="flex">
                    {[...Array(5)].map((_, i) => (
                      <Star
                        key={i}
                        className={`w-4 h-4 ${
                          i < Math.floor(product.store_rating)
                            ? 'text-yellow-400 fill-current'
                            : 'text-gray-300'
                        }`}
                      />
                    ))}
                  </div>
                  <span className="text-gray-600">דירוג מוכר</span>
                </div>
              </div>
              <Shield className="w-6 h-6 text-green-600 mr-auto" />
            </div>

            {/* Actions */}
            <div className="space-y-3">
              <a
                href={product.specs?.affiliate_link}
                target="_blank"
                rel="noopener noreferrer"
                className="block w-full bg-amazon-orange hover:bg-yellow-500 text-amazon-dark text-center py-4 rounded-lg font-bold text-lg transition"
              >
                קנה עכשיו ב-AliExpress
                <ExternalLink className="w-5 h-5 inline mr-2" />
              </a>
              <p className="text-xs text-gray-500 text-center">
                * קישור שותפים - אנו מרוויחים עמלה קטנה על כל רכישה ללא עלות נוספת עבורך
              </p>
            </div>
          </div>
        </div>

        {/* AI Summary Section */}
        {aiSummary && (
          <section className="mb-8">
            <AISummary summary={aiSummary} />
          </section>
        )}

        {/* Product Details */}
        <section className="bg-white rounded-lg shadow-card p-6 mb-8">
          <h2 className="text-xl font-bold mb-4">מפרט טכני</h2>
          <div className="grid md:grid-cols-2 gap-4">
            {Object.entries(product.specs || {}).map(([key, value]) => {
              if (['affiliate_link', 'discount', 'orders'].includes(key)) return null
              return (
                <div key={key} className="flex justify-between border-b border-gray-100 py-2">
                  <span className="text-gray-600">{key.replace(/_/g, ' ')}</span>
                  <span className="font-medium">{value?.toString()}</span>
                </div>
              )
            })}
          </div>
        </section>

        {/* Description */}
        <section className="bg-white rounded-lg shadow-card p-6">
          <h2 className="text-xl font-bold mb-4">תיאור המוצר</h2>
          <p className="text-gray-700 leading-relaxed">{product.description}</p>
        </section>
      </div>
    </Layout>
  )
}
