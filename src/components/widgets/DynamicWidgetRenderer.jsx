import React, { useState } from 'react'
import { 
  BarChart3, Table as TableIcon, Code2, Copy, Check, TrendingUp, TrendingDown, 
  Minus, RefreshCw, Download, Share2, Layers, Sparkles 
} from 'lucide-react'
import useStore from '../../store/useStore'

const DynamicWidgetRenderer = () => {
  const { widgetData, isWidgetLoading, currentJobId, fetchWidgetData, addNotification } = useStore()
  const [searchTerm, setSearchTerm] = useState('')
  const [copiedType, setCopiedType] = useState(null) // 'iframe' | 'script' | null

  const activeJobId = currentJobId || 'nexus-agent-demo'

  const handleCopy = (text, type) => {
    navigator.clipboard.writeText(text)
    setCopiedType(type)
    addNotification('Код скопійовано в буфер обміну!', 'success')
    setTimeout(() => setCopiedType(null), 2500)
  }

  const iframeSnippet = `<iframe src="http://localhost:8000/api/v1/widget/${activeJobId}" width="100%" height="600" frameborder="0"></iframe>`
  const scriptSnippet = `<script src="http://localhost:8000/static/widget.js" data-agent="${activeJobId}"></script>`

  // Fallback / default data if backend data hasn't loaded yet
  const title = widgetData?.title || `NEXUS Autonomous Agent #${activeJobId.slice(0, 8)}`
  const summary = widgetData?.summary || "Агент успішно опрацював ціль, згенерував перевірений план та виконав усі ізольовані кроки."
  const metrics = widgetData?.metrics || [
    { label: 'Точність консенсусу', value: '98.4%', change: '+4.2%', trend: 'up' },
    { label: 'Час виконання', value: '240 ms', change: '-18%', trend: 'up' },
    { label: 'Використано токенів', value: '3,420', change: 'Оптимізовано', trend: 'neutral' },
    { label: 'Статус верифікації', value: 'PASS (100%)', change: '0 збоїв', trend: 'up' },
  ]
  const tableHeaders = widgetData?.table?.headers || ["Крок/Нода", "Модель", "Інструмент", "Результат", "Статус"]
  const tableRows = widgetData?.table?.rows || [
    ["node_0 (Intake)", "llama-3.3-70b-versatile", "web_search", "Збір вхідних вимог та специфікацій", "COMPLETED"],
    ["node_1 (Consensus)", "Consensus Zoo (4 LLMs)", "triangulate", "Синтез структурованого плану", "COMPLETED"],
    ["node_2 (Execution)", "qwen/qwen3-32b", "python_executor", "Обчислення та трансформація даних", "COMPLETED"],
    ["node_3 (Critic)", "llama-3.1-8b-instant", "verify_step", "Формальна перевірка та стискання", "COMPLETED"]
  ]
  const chartLabels = widgetData?.chart?.labels || ["Intake", "Consensus", "Code Exec", "Self-Healing", "Verification"]
  const chartDatasets = widgetData?.chart?.datasets || [
    { label: "Час виконання (ms)", data: [120, 310, 180, 45, 90], backgroundColor: "#3b82f6" },
    { label: "Упевненість (%)", data: [95, 99, 92, 88, 98], backgroundColor: "#10b981" }
  ]

  const filteredRows = tableRows.filter(row => 
    row.some(cell => String(cell).toLowerCase().includes(searchTerm.toLowerCase()))
  )

  return (
    <div className="h-full flex flex-col p-6 overflow-y-auto custom-scrollbar bg-[#0A0A0E] text-white">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between pb-6 border-b border-white/10 gap-4 mb-6">
        <div>
          <div className="flex items-center space-x-2 text-xs font-bold uppercase tracking-widest text-emerald-400 mb-1">
            <Layers className="w-4 h-4" />
            <span>Interactive Output Widget • Autonomous Analytics</span>
          </div>
          <h2 className="text-2xl font-bold tracking-tight text-white flex items-center gap-3">
            {title}
            <span className="text-xs font-mono font-normal bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 px-2.5 py-0.5 rounded-full">
              LIVE WIDGET
            </span>
          </h2>
          <p className="text-xs text-gray-400 mt-1 max-w-2xl">{summary}</p>
        </div>

        <div className="flex items-center gap-2 shrink-0">
          <button
            onClick={() => fetchWidgetData(activeJobId)}
            className="flex items-center gap-1.5 px-3 py-2 rounded-lg bg-white/5 hover:bg-white/10 border border-white/10 text-xs font-semibold transition-all"
            title="Оновити дані віджета"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${isWidgetLoading ? 'animate-spin' : ''}`} />
            Refresh
          </button>
          <button
            onClick={() => handleCopy(iframeSnippet, 'iframe')}
            className="flex items-center gap-1.5 px-3 py-2 rounded-lg bg-blue-600/20 hover:bg-blue-600/30 border border-blue-500/30 text-blue-400 text-xs font-semibold transition-all"
          >
            <Share2 className="w-3.5 h-3.5" />
            Embed
          </button>
        </div>
      </div>

      {/* KPI Metrics Cards */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        {metrics.map((metric, i) => (
          <div key={i} className="p-4 rounded-xl bg-white/[0.02] border border-white/10 hover:border-white/20 transition-all">
            <div className="text-xs text-gray-400 font-medium mb-1">{metric.label}</div>
            <div className="text-2xl font-bold text-white tracking-tight">{metric.value}</div>
            <div className="flex items-center text-xs mt-2 font-mono">
              {metric.trend === 'up' ? (
                <TrendingUp className="w-3.5 h-3.5 text-emerald-400 mr-1" />
              ) : metric.trend === 'down' ? (
                <TrendingDown className="w-3.5 h-3.5 text-rose-400 mr-1" />
              ) : (
                <Minus className="w-3.5 h-3.5 text-gray-400 mr-1" />
              )}
              <span className={
                metric.trend === 'up' ? 'text-emerald-400' :
                metric.trend === 'down' ? 'text-rose-400' : 'text-gray-400'
              }>
                {metric.change}
              </span>
            </div>
          </div>
        ))}
      </div>

      {/* Chart Visualization */}
      <div className="p-6 rounded-xl bg-white/[0.02] border border-white/10 mb-8">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center space-x-2">
            <BarChart3 className="w-4 h-4 text-blue-400" />
            <h3 className="text-sm font-bold text-white">Продуктивність та Впевненість за Нодами</h3>
          </div>
          <div className="flex items-center space-x-4 text-xs font-mono text-gray-400">
            <div className="flex items-center gap-1.5">
              <span className="w-2.5 h-2.5 rounded-sm bg-blue-500"></span>
              <span>Час (ms)</span>
            </div>
            <div className="flex items-center gap-1.5">
              <span className="w-2.5 h-2.5 rounded-sm bg-emerald-500"></span>
              <span>Впевненість (%)</span>
            </div>
          </div>
        </div>

        {/* CSS/SVG Responsive Bar Chart */}
        <div className="h-44 w-full flex items-end gap-6 pt-4 px-2">
          {chartLabels.map((label, idx) => {
            const timeVal = chartDatasets[0]?.data?.[idx] || 0;
            const confVal = chartDatasets[1]?.data?.[idx] || 0;
            const maxVal = 350;
            const timeHeight = Math.min(100, Math.round((timeVal / maxVal) * 100));
            const confHeight = Math.min(100, Math.round((confVal / 100) * 100));

            return (
              <div key={idx} className="flex-1 flex flex-col items-center h-full justify-end group">
                <div className="w-full flex items-end justify-center gap-1.5 h-32">
                  <div
                    style={{ height: `${timeHeight}%` }}
                    className="w-1/2 max-w-[24px] bg-blue-500/80 hover:bg-blue-400 rounded-t transition-all relative group-hover:shadow-[0_0_12px_rgba(59,130,246,0.5)]"
                    title={`Час: ${timeVal} ms`}
                  />
                  <div
                    style={{ height: `${confHeight}%` }}
                    className="w-1/2 max-w-[24px] bg-emerald-500/80 hover:bg-emerald-400 rounded-t transition-all relative group-hover:shadow-[0_0_12px_rgba(16,185,129,0.5)]"
                    title={`Впевненість: ${confVal}%`}
                  />
                </div>
                <div className="text-[11px] font-mono text-gray-400 mt-2 truncate max-w-full">
                  {label}
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Interactive Data Table with Search */}
      <div className="p-6 rounded-xl bg-white/[0.02] border border-white/10 mb-8">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-4">
          <div className="flex items-center space-x-2">
            <TableIcon className="w-4 h-4 text-purple-400" />
            <h3 className="text-sm font-bold text-white">Журнал виконання кроків (Step Trace)</h3>
          </div>
          <div className="flex items-center gap-3">
            <input
              type="text"
              placeholder="Пошук по кроках..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="px-3 py-1.5 bg-black/40 border border-white/10 rounded-lg text-xs text-white placeholder-gray-500 outline-none focus:border-blue-500 transition-all w-52"
            />
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead>
              <tr className="border-b border-white/10 text-gray-400 font-mono">
                {tableHeaders.map((head, i) => (
                  <th key={i} className="pb-3 px-3 font-semibold">{head}</th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-white/5 font-mono">
              {filteredRows.map((row, rIdx) => (
                <tr key={rIdx} className="hover:bg-white/[0.02] transition-colors">
                  {row.map((cell, cIdx) => (
                    <td key={cIdx} className="py-3 px-3 text-gray-300">
                      {cIdx === row.length - 1 ? (
                        <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                          {cell}
                        </span>
                      ) : cell}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Embed Code Snippet Generator */}
      <div className="p-6 rounded-xl bg-white/[0.02] border border-white/10">
        <div className="flex items-center space-x-2 mb-4">
          <Code2 className="w-4 h-4 text-blue-400" />
          <h3 className="text-sm font-bold text-white">Вбудовування віджета (Embed & SDK)</h3>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          {/* iframe */}
          <div className="p-4 rounded-lg bg-black/50 border border-white/5">
            <div className="flex items-center justify-between mb-2">
              <span className="text-xs font-mono text-gray-400">HTML iFrame Code</span>
              <button
                onClick={() => handleCopy(iframeSnippet, 'iframe')}
                className="flex items-center text-xs text-blue-400 hover:text-blue-300 font-mono transition-colors"
              >
                {copiedType === 'iframe' ? <Check className="w-3.5 h-3.5 mr-1" /> : <Copy className="w-3.5 h-3.5 mr-1" />}
                {copiedType === 'iframe' ? 'Скопійовано' : 'Копіювати'}
              </button>
            </div>
            <pre className="text-[11px] font-mono text-gray-300 overflow-x-auto whitespace-pre-wrap break-all p-2 bg-black/40 rounded border border-white/5">
              {iframeSnippet}
            </pre>
          </div>

          {/* script tag */}
          <div className="p-4 rounded-lg bg-black/50 border border-white/5">
            <div className="flex items-center justify-between mb-2">
              <span className="text-xs font-mono text-gray-400">JS Widget SDK</span>
              <button
                onClick={() => handleCopy(scriptSnippet, 'script')}
                className="flex items-center text-xs text-blue-400 hover:text-blue-300 font-mono transition-colors"
              >
                {copiedType === 'script' ? <Check className="w-3.5 h-3.5 mr-1" /> : <Copy className="w-3.5 h-3.5 mr-1" />}
                {copiedType === 'script' ? 'Скопійовано' : 'Копіювати'}
              </button>
            </div>
            <pre className="text-[11px] font-mono text-gray-300 overflow-x-auto whitespace-pre-wrap break-all p-2 bg-black/40 rounded border border-white/5">
              {scriptSnippet}
            </pre>
          </div>
        </div>
      </div>
    </div>
  );
};

export default DynamicWidgetRenderer;
