import Link from 'next/link'
import { Sparkles, Cpu, Star, TrendingDown } from 'lucide-react'

export default function HeroBanner() {
  return (
    <div className="bg-gradient-to-r from-amazon-dark to-amazon-light text-white">
      <div className="container mx-auto px-4 py-8">
        <div className="grid md:grid-cols-2 gap-8 items-center">
          {/* Left content */}
          <div>
            <h1 className="text-4xl md:text-5xl font-bold mb-4">
              קניות חכמות ב-AliExpress
            </h1>
            <p className="text-xl text-gray-300 mb-6">
              AI, מעקב מחירים, ומוצרים כשרים - הכל במקום אחד
            </p>
            
            <div className="grid grid-cols-2 gap-4 mb-8">
              <div className="bg-white/10 backdrop-blur rounded-lg p-4">
                <Sparkles className="w-8 h-8 text-amazon-orange mb-2" />
                <h3 className="font-bold">סיכום AI</h3>
                <p className="text-sm text-gray-300">3 סיבות לקנות/לוותר</p>
              </div>
              <div className="bg-white/10 backdrop-blur rounded-lg p-4">
                <Cpu className="w-8 h-8 text-amazon-orange mb-2" />
                <h3 className="font-bold">בונה מחשבים</h3>
                <p className="text-sm text-gray-300">תאימות אוטומטית</p>
              </div>
              <div className="bg-white/10 backdrop-blur rounded-lg p-4">
                <Star className="w-8 h-8 text-amazon-orange mb-2" />
                <h3 className="font-bold">טכנולוגיה כשרה</h3>
                <p className="text-sm text-gray-300">מוצרים לשומרי מצוות</p>
              </div>
              <div className="bg-white/10 backdrop-blur rounded-lg p-4">
                <TrendingDown className="w-8 h-8 text-amazon-orange mb-2" />
                <h3 className="font-bold">מעקב מחירים</h3>
                <p className="text-sm text-gray-300">התראות על מבצעים</p>
              </div>
            </div>

            <div className="flex gap-4">
              <Link
                href="/kosher"
                className="bg-amazon-orange hover:bg-yellow-500 text-amazon-dark px-6 py-3 rounded-lg font-bold transition"
              >
                גלה מוצרים כשרים
              </Link>
              <Link
                href="/workstation-builder"
                className="bg-white/20 hover:bg-white/30 text-white px-6 py-3 rounded-lg font-bold transition"
              >
                בנה תחנת עבודה
              </Link>
            </div>
          </div>

          {/* Right - Featured products preview */}
          <div className="hidden md:grid grid-cols-2 gap-4">
            <div className="bg-white rounded-lg p-4 text-gray-800 transform rotate-2 hover:rotate-0 transition">
              <div className="bg-gray-100 aspect-square rounded mb-3 flex items-center justify-center">
                <span className="text-4xl">⏰</span>
              </div>
              <p className="font-bold text-sm">שעון שבת דיגיטלי</p>
              <p className="text-amazon-blue font-bold">$18.99</p>
            </div>
            <div className="bg-white rounded-lg p-4 text-gray-800 transform -rotate-2 hover:rotate-0 transition mt-8">
              <div className="bg-gray-100 aspect-square rounded mb-3 flex items-center justify-center">
                <span className="text-4xl">🎮</span>
              </div>
              <p className="font-bold text-sm">RTX 5080 24GB</p>
              <p className="text-amazon-blue font-bold">$1,599</p>
            </div>
            <div className="bg-white rounded-lg p-4 text-gray-800 transform -rotate-1 hover:rotate-0 transition">
              <div className="bg-gray-100 aspect-square rounded mb-3 flex items-center justify-center">
                <span className="text-4xl">💡</span>
              </div>
              <p className="font-bold text-sm">מנורת שבת LED</p>
              <p className="text-amazon-blue font-bold">$34.50</p>
            </div>
            <div className="bg-white rounded-lg p-4 text-gray-800 transform rotate-3 hover:rotate-0 transition mt-8">
              <div className="bg-gray-100 aspect-square rounded mb-3 flex items-center justify-center">
                <span className="text-4xl">🖥️</span>
              </div>
              <p className="font-bold text-sm">AMD Ryzen 9950X</p>
              <p className="text-amazon-blue font-bold">$649.99</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
