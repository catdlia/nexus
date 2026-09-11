import React from 'react'
import { Brain, Cpu, CheckCircle2, AlertCircle, Clock, Sparkles, Scale } from 'lucide-react'
import useStore from '../../store/useStore'

const BrainstormingStepper = () => {
  const { brainstormingStatus, isThinking, executionStatus } = useStore()

  return (
    <div className="h-full flex flex-col p-6 overflow-y-auto custom-scrollbar bg-[#0A0A0E] text-white">
      {/* Header */}
      <div className="flex items-center justify-between pb-6 border-b border-white/10 mb-6">
        <div>
          <div className="flex items-center space-x-2 text-xs font-bold uppercase tracking-widest text-blue-400 mb-1">
            <Cpu className="w-4 h-4" />
            <span>Consensus Engine • Triangulation Hub</span>
          </div>
          <h2 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2">
            Model Zoo Brainstorming
            {isThinking && (
              <span className="flex h-2.5 w-2.5 relative">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-blue-400 opacity-75"></span>
                <span className="relative inline-flex rounded-full h-2.5 w-2.5 bg-blue-500"></span>
              </span>
            )}
          </h2>
          <p className="text-xs text-gray-400 mt-1">
            Паралельне опитування пулу передових LLM з арбітражем результатів Суддею-синтезатором.
          </p>
        </div>
        <div className="flex items-center gap-2 bg-white/5 border border-white/10 px-3 py-1.5 rounded-lg text-xs font-mono">
          <span className="text-gray-400">Status:</span>
          <span className={
            executionStatus === 'processing' ? 'text-blue-400 font-bold animate-pulse' :
            executionStatus === 'completed' ? 'text-emerald-400 font-bold' :
            executionStatus === 'paused' ? 'text-amber-400 font-bold' : 'text-gray-400'
          }>
            {executionStatus.toUpperCase()}
          </span>
        </div>
      </div>

      {/* Grid of Models */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8">
        {brainstormingStatus.map((model, idx) => {
          const isJudge = model.id.includes('judge') || model.id.includes('8b');
          const isThinkingModel = isThinking && (model.status === 'idle' || model.status === 'thinking');

          return (
            <div
              key={model.id}
              className={`p-5 rounded-xl border transition-all duration-300 relative overflow-hidden ${
                isJudge
                  ? 'md:col-span-2 bg-gradient-to-r from-purple-950/30 to-blue-950/20 border-purple-500/30 shadow-[0_0_20px_rgba(168,85,247,0.1)]'
                  : 'bg-white/[0.02] border-white/10 hover:border-white/20'
              }`}
            >
              <div className="flex items-start justify-between mb-3">
                <div className="flex items-center space-x-3">
                  <div className={`p-2 rounded-lg ${
                    isJudge ? 'bg-purple-500/20 text-purple-400' : 'bg-blue-500/10 text-blue-400'
                  }`}>
                    {isJudge ? <Scale className="w-5 h-5" /> : <Brain className="w-5 h-5" />}
                  </div>
                  <div>
                    <div className="font-bold text-sm text-white flex items-center gap-2">
                      {model.name}
                      {isJudge && (
                        <span className="text-[10px] bg-purple-500/20 text-purple-300 px-2 py-0.5 rounded-full uppercase tracking-wider font-semibold">
                          Arbiter
                        </span>
                      )}
                    </div>
                    <div className="text-[11px] font-mono text-gray-500">{model.id}</div>
                  </div>
                </div>

                {/* Status Indicator */}
                <div>
                  {model.status === 'completed' ? (
                    <span className="flex items-center text-xs font-semibold text-emerald-400 bg-emerald-500/10 border border-emerald-500/20 px-2.5 py-1 rounded-full">
                      <CheckCircle2 className="w-3.5 h-3.5 mr-1.5" /> Done
                    </span>
                  ) : model.status === 'failed' ? (
                    <span className="flex items-center text-xs font-semibold text-rose-400 bg-rose-500/10 border border-rose-500/20 px-2.5 py-1 rounded-full">
                      <AlertCircle className="w-3.5 h-3.5 mr-1.5" /> Fallback
                    </span>
                  ) : isThinkingModel ? (
                    <span className="flex items-center text-xs font-semibold text-blue-400 bg-blue-500/10 border border-blue-500/20 px-2.5 py-1 rounded-full animate-pulse">
                      <Sparkles className="w-3.5 h-3.5 mr-1.5 animate-spin" /> Thinking...
                    </span>
                  ) : (
                    <span className="flex items-center text-xs font-mono text-gray-500 bg-white/5 border border-white/10 px-2.5 py-1 rounded-full">
                      <Clock className="w-3.5 h-3.5 mr-1.5" /> Standby
                    </span>
                  )}
                </div>
              </div>

              {/* Performance / Latency */}
              <div className="flex items-center justify-between text-[11px] font-mono text-gray-400 pt-2 border-t border-white/5">
                <span>Latency: {model.latency ? `${model.latency} ms` : '—'}</span>
                <span>Role: {isJudge ? 'Consensus Synthesis' : 'Independent Strategy'}</span>
              </div>

              {/* Preview Snippet if available */}
              {model.preview && (
                <div className="mt-3 p-2.5 rounded-lg bg-black/40 border border-white/5 text-[11px] text-gray-300 font-mono line-clamp-2">
                  {model.preview}
                </div>
              )}
            </div>
          );
        })}
      </div>

      {/* Consensus Summary Banner */}
      <div className="mt-auto p-6 rounded-2xl bg-gradient-to-r from-blue-950/40 via-purple-950/20 to-slate-900 border border-white/10 relative overflow-hidden">
        <div className="flex items-center space-x-3 mb-2">
          <Sparkles className="w-5 h-5 text-blue-400" />
          <h3 className="font-bold text-sm text-white">Автономний арбітраж та верифікація планів</h3>
        </div>
        <p className="text-xs text-gray-400 leading-relaxed max-w-3xl">
          NEXUS IDE забезпечує захист від галюцинацій завдяки крос-перевірці між сімействами Llama 4, Qwen 3 та Llama 3.3.
          Кожна пропозиція DAG проходить валідацію на ациклічність, фільтрацію прав Least-Privilege та автоматичну інжекцію контрольних точок (Breakpoints).
        </p>
      </div>
    </div>
  );
};

export default BrainstormingStepper;
