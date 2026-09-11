import React from 'react'
import { 
  Activity, Terminal, Brain, Database, AlertTriangle, ThumbsUp, ThumbsDown, 
  MessageSquare, Plus, Home, PauseCircle, Play, Cpu, CheckCircle2, ShieldAlert
} from 'lucide-react'
import useStore from '../../store/useStore'

const AVAILABLE_MODELS = [
  "llama-3.3-70b-versatile",
  "meta-llama/llama-4-scout-17b-16e-instruct",
  "qwen/qwen3-32b",
  "openai/gpt-oss-120b",
  "llama-3.1-8b-instant"
];

const Sidebar = () => {
  const { 
    selectedNodeData, 
    selectedEdgeData, 
    createNewAnalysis, 
    closeProject,
    updateNodeModel,
    toggleNodeBreakpoint,
    resumeExecution,
    executionStatus,
    currentJobId,
    addNotification
  } = useStore()

  const handleModelChange = (e) => {
    if (selectedNodeData?.id) {
      updateNodeModel(selectedNodeData.id, e.target.value);
      addNotification(`Модель оновлено на ${e.target.value}`, 'success');
    }
  };

  const handleBreakpointToggle = () => {
    if (selectedNodeData?.id) {
      toggleNodeBreakpoint(selectedNodeData.id);
      addNotification(
        selectedNodeData.is_breakpoint ? 'Breakpoint знято' : 'Breakpoint встановлено', 
        'info'
      );
    }
  };

  return (
    <div className="h-full flex flex-col glass-panel overflow-hidden bg-[#0A0A0E] text-white">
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
          <div className="text-white font-bold tracking-widest flex items-center text-xs">
            <span className="w-2 h-2 rounded-full bg-[#3b82f6] shadow-[0_0_10px_#3b82f6] mr-2.5 animate-pulse"></span>
            NEXUS INSPECTOR
          </div>
          <button 
            onClick={createNewAnalysis}
            className="p-1.5 rounded-lg bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-500 border border-emerald-500/20 transition-all shadow-[0_0_10px_rgba(16,185,129,0.1)]"
            title="Створити нову сесію"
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
              <div className="flex items-center justify-between mb-1">
                <div className="text-[10px] uppercase tracking-widest text-blue-400 font-bold">
                  {selectedNodeData.role || 'TASK'} NODE
                </div>
                {selectedNodeData.is_breakpoint && (
                  <span className="flex items-center text-[10px] font-bold text-amber-400 bg-amber-500/10 border border-amber-500/20 px-2 py-0.5 rounded-full">
                    <PauseCircle className="w-3 h-3 mr-1" /> Breakpoint
                  </span>
                )}
              </div>
              <div className="text-lg font-bold text-white mb-2">{selectedNodeData.label || selectedNodeData.id}</div>
              
              <div className="flex flex-wrap gap-1.5 text-[10px] font-mono">
                <span className="bg-white/5 border border-white/10 px-2 py-0.5 rounded text-gray-300">
                  ID: {selectedNodeData.id}
                </span>
                <span className="bg-white/5 border border-white/10 px-2 py-0.5 rounded text-emerald-400">
                  Status: {selectedNodeData.status || 'active'}
                </span>
              </div>
            </div>

            {/* PER-NODE MODEL SELECTOR (TASK-07) */}
            <div className="p-3 rounded-lg bg-white/[0.02] border border-white/10">
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Cpu className="w-3.5 h-3.5 mr-2 text-blue-400" /> Model Zoo Assignment
              </div>
              <select
                value={selectedNodeData.model || 'llama-3.3-70b-versatile'}
                onChange={handleModelChange}
                className="w-full bg-black/60 border border-white/10 rounded-lg p-2 text-xs text-gray-200 outline-none focus:border-blue-500 transition-all font-mono"
              >
                {AVAILABLE_MODELS.map((model) => (
                  <option key={model} value={model}>
                    {model}
                  </option>
                ))}
              </select>
              <p className="text-[10px] text-gray-500 mt-1.5">
                Вибір моделі ізольовано для цієї ноди під час виконання.
              </p>
            </div>

            {/* BREAKPOINT CONTROL (TASK-08) */}
            <div className="p-3 rounded-lg bg-white/[0.02] border border-white/10">
              <div className="flex items-center justify-between">
                <div className="flex items-center text-xs font-bold uppercase tracking-wider text-amber-400">
                  <PauseCircle className="w-3.5 h-3.5 mr-2" /> Execution Breakpoint
                </div>
                <button
                  onClick={handleBreakpointToggle}
                  className={`px-2.5 py-1 rounded text-xs font-semibold transition-all border ${
                    selectedNodeData.is_breakpoint
                      ? 'bg-amber-500/20 text-amber-300 border-amber-500/40 shadow-[0_0_10px_rgba(245,158,11,0.2)]'
                      : 'bg-white/5 text-gray-400 border-white/10 hover:text-white'
                  }`}
                >
                  {selectedNodeData.is_breakpoint ? 'Active' : 'Enable'}
                </button>
              </div>
              <p className="text-[10px] text-gray-500 mt-1.5">
                Пауза графа перед виконанням цієї ноди для перевірки людиною.
              </p>
            </div>

            {/* Reasoning */}
            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Brain className="w-3.5 h-3.5 mr-2 text-purple-400" /> Reasoning (Хід думок)
              </div>
              <div className="text-gray-300 bg-purple-500/10 p-3 rounded-lg border border-purple-500/20 text-xs leading-relaxed">
                {selectedNodeData.reasoning || selectedNodeData.instruction || 'Очікує виконання інструкції.'}
              </div>
            </div>

            {/* Logs */}
            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Terminal className="w-3.5 h-3.5 mr-2 text-emerald-400" /> Execution Logs
              </div>
              <div className="text-gray-400 bg-black/60 p-3 rounded-lg border border-white/5 whitespace-pre-wrap leading-relaxed font-mono text-[10px] max-h-40 overflow-y-auto custom-scrollbar">
                {Array.isArray(selectedNodeData.logs) 
                  ? selectedNodeData.logs.join('\n') 
                  : (selectedNodeData.summary || "No active logs for this node.")}
              </div>
            </div>

            {/* HUMAN FEEDBACK / BREAKPOINT RESUME */}
            <div className="pt-4 border-t border-white/10">
              <div className="text-[10px] text-gray-500 mb-3 uppercase tracking-widest font-bold flex items-center">
                <AlertTriangle className="w-3 h-3 mr-1.5" /> Контроль виконання (Human-in-the-Loop)
              </div>

              {executionStatus === 'paused' && (
                <div className="mb-3 p-2.5 rounded-lg bg-amber-500/10 border border-amber-500/20 text-amber-300 text-xs flex items-center">
                  <ShieldAlert className="w-4 h-4 mr-2 shrink-0 animate-bounce" />
                  Пайплайн на паузі. Схваліть або відхиліть крок.
                </div>
              )}

              <div className="flex space-x-2">
                <button 
                  onClick={() => resumeExecution(currentJobId, true, "Approved by engineer")}
                  className="flex-1 py-2 bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-400 border border-emerald-500/20 rounded-lg text-xs font-bold flex items-center justify-center transition-all shadow-[0_0_10px_rgba(16,185,129,0.1)]"
                >
                  <ThumbsUp className="w-3.5 h-3.5 mr-1.5" /> Approve / Run
                </button>
                <button 
                  onClick={() => resumeExecution(currentJobId, false, "Rejected by engineer - requires heal")}
                  className="flex-1 py-2 bg-rose-500/10 hover:bg-rose-500/20 text-rose-400 border border-rose-500/20 rounded-lg text-xs font-bold flex items-center justify-center transition-all shadow-[0_0_10px_rgba(244,63,94,0.1)]"
                >
                  <ThumbsDown className="w-3.5 h-3.5 mr-1.5" /> Reject / Heal
                </button>
              </div>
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
                  ID: {selectedEdgeData.id}
                </span>
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Type: {selectedEdgeData.data?.type || 'DAG Edge'}
                </span>
              </div>
            </div>

            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Database className="w-3.5 h-3.5 mr-2 text-blue-400" /> Payload (Шина даних)
              </div>
              <div className="text-gray-300 bg-[#0A0A0E] p-3 rounded-lg border border-white/10 font-mono text-xs leading-relaxed break-all">
                {selectedEdgeData.content || 'Зв\'язок активний. Дані синхронізуються між нодами.'}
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
            <p className="text-gray-500 text-xs">Клікніть на ноду або ребро зв'язку, щоб переглянути деталі, налаштувати модель або встановити Breakpoint.</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default Sidebar