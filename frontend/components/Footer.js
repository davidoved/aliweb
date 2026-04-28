import Link from 'next/link'
import { Star, Cpu, TrendingDown, Shield } from 'lucide-react'

export default function Footer() {
  return (
    <footer className="bg-amazon-light text-white">
      {/* Features */}
      <div className="bg-amazon-dark py-8">
        <div className="container mx-auto px-4">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
            <div className="flex items-center gap-3">
              <div className="bg-amazon-orange p-3 rounded-full">
                <Star className="w-6 h-6 text-amazon-dark" />
              </div>
              <div>
                <h4 className="font-bold">ביקורות AI</h4>
                <p className="text-sm text-gray-300">סיכום חכם של ביקורות</p>
              </div>
            </div>
            <div className="flex items-center gap-3">
              <div className="bg-amazon-orange p-3 rounded-full">
                <Cpu className="w-6 h-6 text-amazon-dark" />
              </div>
              <div>
                <h4 className="font-bold">תאימות חומרה</h4>
                <p className="text-sm text-gray-300">בניית מחשבים מושלמת</p>
              </div>
            </div>
            <div className="flex items-center gap-3">
              <div className="bg-amazon-orange p-3 rounded-full">
                <TrendingDown className="w-6 h-6 text-amazon-dark" />
              </div>
              <div>
                <h4 className="font-bold">מעקב מחירים</h4>
                <p className="text-sm text-gray-300">התראות על ירידות מחיר</p>
              </div>
            </div>
            <div className="flex items-center gap-3">
              <div className="bg-amazon-orange p-3 rounded-full">
                <Shield className="w-6 h-6 text-amazon-dark" />
              </div>
              <div>
                <h4 className="font-bold">אמינות מוכרים</h4>
                <p className="text-sm text-gray-300">דירוג ובדיקת מוכרים</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Links */}
      <div className="py-8 border-t border-gray-600">
        <div className="container mx-auto px-4">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            <div>
              <h5 className="font-bold mb-4">דע אותנו</h5>
              <ul className="space-y-2 text-sm text-gray-300">
                <li><Link href="/about" className="hover:text-amazon-orange">אודות</Link></li>
                <li><Link href="/careers" className="hover:text-amazon-orange">קריירה</Link></li>
                <li><Link href="/press" className="hover:text-amazon-orange">עיתונות</Link></li>
              </ul>
            </div>
            <div>
              <h5 className="font-bold mb-4">הכנסה</h5>
              <ul className="space-y-2 text-sm text-gray-300">
                <li><Link href="/affiliate" className="hover:text-amazon-orange">תכנית שותפים</Link></li>
                <li><Link href="/advertise" className="hover:text-amazon-orange">פרסום מוצרים</Link></li>
                <li><Link href="/api" className="hover:text-amazon-orange">API</Link></li>
              </ul>
            </div>
            <div>
              <h5 className="font-bold mb-4">תשלום</h5>
              <ul className="space-y-2 text-sm text-gray-300">
                <li><Link href="/business" className="hover:text-amazon-orange">חשבון עסקי</Link></li>
                <li><Link href="/shop" className="hover:text-amazon-orange">מכור איתנו</Link></li>
              </ul>
            </div>
            <div>
              <h5 className="font-bold mb-4">עזרה</h5>
              <ul className="space-y-2 text-gray-300">
                <li><Link href="/help" className="hover:text-amazon-orange">מרכז עזרה</Link></li>
                <li><Link href="/returns" className="hover:text-amazon-orange">החזרות</Link></li>
                <li><Link href="/contact" className="hover:text-amazon-orange">צור קשר</Link></li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      {/* Bottom */}
      <div className="py-4 border-t border-gray-600">
        <div className="container mx-auto px-4 text-center text-sm text-gray-400">
          <p>© 2024 Ali Smart Finder. כל הזכויות שמורות.</p>
          <p className="mt-2">האתר משתמש בקישורי שותפים של AliExpress</p>
        </div>
      </div>
    </footer>
  )
}
