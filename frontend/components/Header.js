import { useState } from 'react'
import { Search, ShoppingCart, Menu, Star, Cpu, Clock } from 'lucide-react'
import Link from 'next/link'

export default function Header() {
  const [searchQuery, setSearchQuery] = useState('')

  return (
    <header className="sticky top-0 z-50">
      {/* Top bar */}
      <div className="bg-amazon-dark text-white">
        <div className="container mx-auto px-4 py-3 flex items-center gap-4">
          {/* Logo */}
          <Link href="/" className="flex items-center gap-2 hover:opacity-80 transition">
            <div className="bg-amazon-orange text-amazon-dark px-3 py-1 rounded font-bold text-lg">
              Ali Smart
            </div>
            <span className="text-sm text-gray-300">Finder</span>
          </Link>

          {/* Search Bar */}
          <div className="flex-1 max-w-2xl mx-4">
            <div className="flex rounded-lg overflow-hidden">
              <select className="bg-gray-100 text-gray-700 px-3 py-2 text-sm border-r border-gray-300 outline-none">
                <option>הכל</option>
                <option>כשר</option>
                <option>חומרה</option>
                <option>אלקטרוניקה</option>
              </select>
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="חפש מוצרים..."
                className="flex-1 px-4 py-2 text-gray-800 outline-none"
              />
              <button className="bg-amazon-orange hover:bg-yellow-500 px-6 py-2 transition">
                <Search className="w-5 h-5 text-amazon-dark" />
              </button>
            </div>
          </div>

          {/* Right section */}
          <div className="flex items-center gap-6">
            {/* Language */}
            <div className="hidden md:flex items-center gap-1 text-sm">
              <span>🇮🇱</span>
              <span className="font-bold">HE</span>
            </div>

            {/* Cart */}
            <Link href="/cart" className="flex items-center gap-1 hover:text-amazon-orange transition">
              <div className="relative">
                <ShoppingCart className="w-7 h-7" />
                <span className="absolute -top-1 -right-1 bg-amazon-orange text-amazon-dark rounded-full w-5 h-5 flex items-center justify-center text-xs font-bold">
                  0
                </span>
              </div>
              <span className="hidden md:inline font-bold">עגלה</span>
            </Link>
          </div>
        </div>
      </div>

      {/* Navigation bar */}
      <div className="bg-amazon-light text-white">
        <div className="container mx-auto px-4 py-2 flex items-center gap-6 text-sm">
          <button className="flex items-center gap-1 hover:text-amazon-orange transition">
            <Menu className="w-5 h-5" />
            <span>תפריט</span>
          </button>

          <Link href="/kosher" className="flex items-center gap-1 hover:text-amazon-orange transition">
            <Star className="w-4 h-4 text-yellow-400" />
            <span>טכנולוגיה כשרה</span>
          </Link>

          <Link href="/workstation-builder" className="flex items-center gap-1 hover:text-amazon-orange transition">
            <Cpu className="w-4 h-4" />
            <span>בונה תחנות עבודה</span>
          </Link>

          <Link href="/deals" className="flex items-center gap-1 hover:text-amazon-orange transition">
            <Clock className="w-4 h-4" />
            <span>מבצעים זמניים</span>
          </Link>

          <Link href="/price-tracking" className="hover:text-amazon-orange transition">
            מעקב מחירים
          </Link>

          <Link href="/reviews" className="hover:text-amazon-orange transition">
            ביקורות AI
          </Link>
        </div>
      </div>
    </header>
  )
}
