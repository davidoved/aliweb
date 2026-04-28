import { Check, X, Sparkles, TrendingUp, AlertTriangle } from 'lucide-react'

export default function AISummary({ summary }) {
  if (!summary) return null

  return (
    <div className="ai-summary-box mb-6">
      <div className="flex items-center gap-2 mb-4">
        <Sparkles className="w-6 h-6 text-amazon-blue" />
        <h3 className="text-lg font-bold text-gray-800">
          🤖 סיכום ביקורות מבוסס AI
        </h3>
        <span className="text-sm text-gray-500">
          נוצר אוטומטית מ-{summary.total_reviews || 0} ביקורות
        </span>
      </div>

      {/* Pros */}
      <div className="mb-4">
        <h4 className="font-bold text-green-700 mb-2 flex items-center gap-2">
          <TrendingUp className="w-5 h-5" />
          ✅ 3 סיבות לקנות
        </h4>
        <ul className="space-y-2">
          {summary.pros?.map((pro, index) => (
            <li key={index} className="flex items-start gap-2 text-sm">
              <Check className="w-4 h-4 text-green-600 mt-0.5 flex-shrink-0" />
              <span>{pro}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Cons */}
      <div className="mb-4">
        <h4 className="font-bold text-red-700 mb-2 flex items-center gap-2">
          <AlertTriangle className="w-5 h-5" />
          ⚠️ 3 סיבות לוותר
        </h4>
        <ul className="space-y-2">
          {summary.cons?.map((con, index) => (
            <li key={index} className="flex items-start gap-2 text-sm">
              <X className="w-4 h-4 text-red-600 mt-0.5 flex-shrink-0" />
              <span>{con}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Sentiment Score */}
      <div className="flex items-center gap-4 pt-4 border-t border-gray-200">
        <div>
          <span className="text-sm text-gray-600">ציון סנטימנט:</span>
          <div className="flex items-center gap-2">
            <div className="w-32 h-2 bg-gray-200 rounded-full overflow-hidden">
              <div
                className={`h-full rounded-full ${
                  summary.sentiment_score > 70
                    ? 'bg-green-500'
                    : summary.sentiment_score > 50
                    ? 'bg-yellow-500'
                    : 'bg-red-500'
                }`}
                style={{ width: `${summary.sentiment_score}%` }}
              />
            </div>
            <span className="font-bold text-lg">{summary.sentiment_score}%</span>
          </div>
        </div>

        <div className="border-r border-gray-300 h-8 mx-2" />

        <div>
          <span className="text-sm text-gray-600">נושאים מרכזיים:</span>
          <div className="flex gap-2 mt-1">
            {summary.key_themes?.slice(0, 3).map((theme, index) => (
              <span
                key={index}
                className="text-xs bg-gray-100 text-gray-700 px-2 py-1 rounded"
              >
                {theme}
              </span>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
