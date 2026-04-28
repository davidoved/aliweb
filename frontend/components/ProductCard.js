import Link from 'next/link'
import { Star, ExternalLink, TrendingDown, Clock, Check } from 'lucide-react'

export default function ProductCard({ product, showAIBadge = false }) {
  const discount = product.specs?.discount || 0
  const isKosher = product.kosher_tags && product.kosher_tags.length > 0

  return (
    <div className="product-card bg-white rounded-lg shadow-card hover:shadow-card-hover overflow-hidden">
      {/* Image */}
      <div className="relative aspect-square bg-gray-50 p-4">
        <img
          src={product.image_url || '/placeholder-product.png'}
          alt={product.title}
          className="w-full h-full object-contain"
        />
        
        {/* Badges */}
        <div className="absolute top-2 left-2 flex flex-col gap-2">
          {discount > 0 && (
            <span className="discount-badge">-{discount}%</span>
          )}
          {isKosher && (
            <span className="kosher-badge">
              <Check className="w-3 h-3" />
              כשר
            </span>
          )}
          {showAIBadge && product.ai_summary && (
            <span className="bg-blue-100 text-blue-800 px-2 py-1 rounded text-xs font-semibold flex items-center gap-1">
              🤖 AI
            </span>
          )}
        </div>

        {/* Price drop indicator */}
        {product.is_all_time_low && (
          <div className="absolute bottom-2 left-2 bg-green-100 text-green-800 px-2 py-1 rounded text-xs font-semibold flex items-center gap-1">
            <TrendingDown className="w-3 h-3" />
            מחיר היסטורי!
          </div>
        )}
      </div>

      {/* Content */}
      <div className="p-4">
        {/* Title */}
        <Link href={`/product/${product.id}`}>
          <h3 className="text-sm font-medium text-gray-900 line-clamp-2 hover:text-amazon-blue hover:underline mb-2">
            {product.title}
          </h3>
        </Link>

        {/* Rating */}
        <div className="flex items-center gap-2 mb-2">
          <div className="flex items-center">
            {[...Array(5)].map((_, i) => (
              <Star
                key={i}
                className={`w-4 h-4 ${
                  i < Math.floor(product.rating || 0)
                    ? 'star-filled fill-current'
                    : 'star-empty'
                }`}
              />
            ))}
          </div>
          <span className="text-sm text-amazon-blue hover:underline cursor-pointer">
            {product.review_count}
          </span>
        </div>

        {/* AI Summary Preview */}
        {product.ai_summary && (
          <div className="mb-3 p-2 bg-blue-50 rounded text-xs">
            <p className="font-semibold text-blue-800 mb-1">
              🤖 סיכום AI: {product.ai_summary.pros?.[0]}
            </p>
          </div>
        )}

        {/* Price */}
        <div className="mb-3">
          <div className="flex items-baseline gap-2">
            <span className="price-current">${product.price}</span>
            {product.original_price && (
              <span className="price-original">${product.original_price}</span>
            )}
          </div>
          {product.original_price && (
            <p className="text-sm text-gray-500">
              חיסכון: ${(product.original_price - product.price).toFixed(2)}
            </p>
          )}
        </div>

        {/* Shipping info */}
        <p className="text-sm text-gray-500 mb-3">
          <Clock className="w-3 h-3 inline ml-1" />
          משלוח חינם לישראל
        </p>

        {/* Store */}
        <p className="text-xs text-gray-500 mb-3">
          נמכר על ידי: <span className="text-amazon-blue">{product.store_name}</span>
        </p>

        {/* Actions */}
        <div className="flex gap-2">
          <a
            href={product.specs?.affiliate_link || product.product_url}
            target="_blank"
            rel="noopener noreferrer"
            className="flex-1 btn-amazon text-center py-2 rounded-lg font-medium text-sm"
          >
            קנה עכשיו
            <ExternalLink className="w-4 h-4 inline mr-1" />
          </a>
          <Link
            href={`/product/${product.id}`}
            className="px-3 py-2 border border-gray-300 rounded-lg hover:bg-gray-50"
          >
            פרטים
          </Link>
        </div>
      </div>
    </div>
  )
}
