import { useState } from 'react';
import { AlertTriangle, TrendingUp, AlertCircle, Lightbulb, ChevronDown, ChevronUp } from 'lucide-react';

const insightIcons = {
  trend_deviation: TrendingUp,
  risk_flag: AlertTriangle,
  anomaly: AlertCircle,
  recommendation: Lightbulb,
};

const insightColors = {
  trend_deviation: 'text-blue-500',
  risk_flag: 'text-red-500',
  anomaly: 'text-orange-500',
  recommendation: 'text-yellow-500',
};

export const InsightCard = ({ insight }) => {
  const [expanded, setExpanded] = useState(false);
  const Icon = insightIcons[insight.type] || Lightbulb;
  const colorClass = insightColors[insight.type] || 'text-primary';

  return (
    <div className="bg-card border border-border rounded-lg p-4 mb-4">
      <div
        className="flex items-start justify-between cursor-pointer"
        onClick={() => setExpanded(!expanded)}
      >
        <div className="flex items-start gap-3 flex-1">
          <Icon className={`w-5 h-5 ${colorClass} mt-0.5`} />
          <div className="flex-1">
            <h3 className="font-semibold text-foreground mb-1">{insight.summary}</h3>
            <div className="flex items-center gap-2 text-sm text-muted-foreground">
              <span className="capitalize">{insight.type.replace('_', ' ')}</span>
              <span>•</span>
              <span>Confidence: {insight.confidence}%</span>
            </div>
          </div>
        </div>
        {expanded ? (
          <ChevronUp className="w-5 h-5 text-muted-foreground" />
        ) : (
          <ChevronDown className="w-5 h-5 text-muted-foreground" />
        )}
      </div>

      {expanded && insight.explanation && (
        <div className="mt-4 pt-4 border-t border-border">
          <h4 className="font-medium mb-3 text-foreground">Explanation</h4>
          <div className="space-y-3">
            {insight.explanation.map((exp, index) => (
              <div key={index} className="bg-muted/50 p-3 rounded-lg">
                <div className="flex items-center justify-between mb-1">
                  <span className="font-medium text-foreground">{exp.biomarker}</span>
                  <span className="text-sm font-semibold text-primary">{exp.value}</span>
                </div>
                <p className="text-sm text-muted-foreground">{exp.reason}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

