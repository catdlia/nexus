import React from 'react'
import { Activity, Terminal, Info, Brain, Database, AlertTriangle, ThumbsUp, ThumbsDown, MessageSquare, ChevronLeft, Plus, Home } from 'lucide-react'
import useStore from '../../store/useStore'

const Sidebar = () => {
  const { selectedNodeData, selectedEdgeData, createNewAnalysis, closeProject } = useStore()

  return (
    <div className="h-full flex flex-col glass-panel overflow-hidden">
      {/* Brand / Logo Area */}
      <div className="p-6 border-b border-white/[0.05] shrink-0 bg-black/20 relative">
        <button 
          onClick={closeProject}
          className="flex items-center text-gray-500 hover:text-white transition-colors mb-3 group text-[10px] font-bold uppercase tracking-widest"
        >
          <Home className="w-3 h-3 mr-2 transition-all" />
          Projects
        </button>
        <div className="flex items-center justify-between">
          <div className="text-white font-bold tracking-widest flex items-center">
            <span className="w-2 h-2 rounded-full bg-[#3b82f6] shadow-[0_0_10px_#3b82f6] mr-3 animate-pulse"></span>
            XAI INSPECTOR
          </div>
          <button 
            onClick={createNewAnalysis}
            className="p-1.5 rounded-lg bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-500 border border-emerald-500/20 transition-all shadow-[0_0_10px_rgba(16,185,129,0.1)]"
            title="New Analysis"
          >
            <Plus className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>

      {/* Main Content Area */}
      <div className="flex-1 overflow-y-auto p-4 custom-scrollbar">

        {/* ЯКЩО ВИБРАНА НОДА (АГЕНТ) */}
        {selectedNodeData ? (
          <div className="space-y-5 animate-in fade-in slide-in-from-left-4 duration-300">
            {/* Header */}
            <div>
              <div className="text-[10px] uppercase tracking-widest text-blue-400 mb-1 font-bold">
                {selectedNodeData.role} AGENT
              </div>
              <div className="text-xl font-bold text-white mb-2">{selectedNodeData.id}</div>
              <div className="flex space-x-2 text-[10px] font-mono">
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Model: {selectedNodeData.model}
                </span>
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Time: {selectedNodeData.execution_time}
                </span>
              </div>
            </div>

            {/* Reasoning */}
            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Brain className="w-3.5 h-3.5 mr-2 text-purple-400" /> Reasoning (Хід думок)
              </div>
              <div className="text-gray-300 bg-purple-500/10 p-3 rounded-lg border border-purple-500/20 text-sm leading-relaxed">
                {selectedNodeData.reasoning || 'No reasoning available.'}
              </div>
            </div>

            {/* Logs */}
            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Terminal className="w-3.5 h-3.5 mr-2 text-emerald-400" /> Execution Logs
              </div>
              <div className="text-gray-400 bg-black/60 p-3 rounded-lg border border-white/5 whitespace-pre-wrap leading-relaxed font-mono text-[11px]">
                {selectedNodeData.logs?.join('\n') || "No execution logs."}
              </div>
            </div>

            {/* HUMAN FEEDBACK SECTION */}
            <div className="pt-4 border-t border-white/10">
              <div className="text-[10px] text-gray-500 mb-3 uppercase tracking-widest font-bold flex items-center">
                <AlertTriangle className="w-3 h-3 mr-1.5" /> Оцінка експерта (Feedback)
              </div>

              <div className="space-y-2.5">
                <label className="flex items-center space-x-3 text-sm text-gray-300 cursor-pointer group">
                  <input type="checkbox" className="w-4 h-4 rounded border-white/20 bg-black text-emerald-500 focus:ring-0 focus:ring-offset-0" />
                  <span className="group-hover:text-white transition-colors">Логіка побудована правильно</span>
                </label>

                <label className="flex items-center space-x-3 text-sm text-gray-300 cursor-pointer group">
                  <input type="checkbox" className="w-4 h-4 rounded border-white/20 bg-black text-red-500 focus:ring-0 focus:ring-offset-0" />
                  <span className="text-red-400 group-hover:text-red-300 transition-colors">Галюцинація / Підробка фактів</span>
                </label>

                <label className="flex items-center space-x-3 text-sm text-gray-300 cursor-pointer group">
                  <input type="checkbox" className="w-4 h-4 rounded border-white/20 bg-black text-amber-500 focus:ring-0 focus:ring-offset-0" />
                  <span className="text-amber-400 group-hover:text-amber-300 transition-colors">Неефективне використання інструменту</span>
                </label>
              </div>

              <div className="flex space-x-2 mt-4">
                <button className="flex-1 py-2 bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-400 border border-emerald-500/20 rounded-lg text-xs font-bold flex items-center justify-center transition-all">
                  <ThumbsUp className="w-3.5 h-3.5 mr-1.5" /> Approve
                </button>
                <button className="flex-1 py-2 bg-red-500/10 hover:bg-red-500/20 text-red-400 border border-red-500/20 rounded-lg text-xs font-bold flex items-center justify-center transition-all">
                  <ThumbsDown className="w-3.5 h-3.5 mr-1.5" /> Reject
                </button>
              </div>

              <button className="w-full mt-2 py-2 bg-white/5 hover:bg-white/10 text-gray-300 border border-white/10 rounded-lg text-xs font-bold flex items-center justify-center transition-all">
                <MessageSquare className="w-3.5 h-3.5 mr-1.5" /> Додати коментар для LLM
              </button>
            </div>
          </div>
        )

        /* ЯКЩО ВИБРАНО РЕБРО (ШИНУ ДАНИХ) */
        : selectedEdgeData ? (
          <div className="space-y-5 animate-in fade-in slide-in-from-left-4 duration-300">
             <div>
              <div className="text-[10px] uppercase tracking-widest text-amber-400 mb-1 font-bold">
                DATA BUS INTERCEPT
              </div>
              <div className="text-lg font-bold text-white mb-2">Передача контексту</div>
              <div className="flex space-x-2 text-[10px] font-mono">
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Type: {selectedEdgeData.payload_type || 'Unknown'}
                </span>
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Size: {selectedEdgeData.size || '0 B'}
                </span>
              </div>
            </div>

            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Database className="w-3.5 h-3.5 mr-2 text-blue-400" /> Payload (Вміст)
              </div>
              <div className="text-gray-300 bg-[#0A0A0E] p-3 rounded-lg border border-white/10 font-mono text-xs leading-relaxed break-all">
                {selectedEdgeData.content || 'Empty payload'}
              </div>
            </div>
          </div>
        )

        /* ПУСТИЙ СТАН */
        : (
          <div className="flex flex-col items-center justify-center h-full text-center p-4 opacity-50">
            <div className="w-16 h-16 rounded-2xl border-2 border-dashed border-white/20 flex items-center justify-center mb-4">
              <Activity className="w-8 h-8 text-gray-400" />
            </div>
            <p className="text-gray-300 text-sm font-bold mb-1">Інспектор очікує</p>
            <p className="text-gray-500 text-xs">Клікніть на агента (ноду) або шину даних (лінію), щоб перевірити логіку AI.</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default Sidebar