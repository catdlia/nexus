import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical, Terminal, PauseCircle } from 'lucide-react';

const ActionNode = ({ data }) => {
  const isBreakpoint = !!data?.is_breakpoint;

  return (
    <div className={`relative rounded-2xl bg-zinc-900/90 backdrop-blur-md border shadow-xl shadow-black/40 p-4 transition-all duration-300 cursor-move group hover:border-blue-500/50 ${
           isBreakpoint ? 'border-amber-500/70 shadow-[0_0_25px_rgba(245,158,11,0.25)]' : 'border-zinc-700/50'
         }`}
         style={{ width: 280 }}>
      <div className={`absolute top-0 left-0 right-0 h-1 rounded-t-2xl shadow-[0_0_10px_rgba(59,130,246,0.3)] ${
        isBreakpoint ? 'bg-amber-500 shadow-[0_0_12px_rgba(245,158,11,0.6)]' : 'bg-blue-500/80'
      }`}></div>

      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-zinc-950 bg-blue-500" />
      <Handle type="target" position={Position.Top} id="top" className="w-3 h-3 border-2 border-zinc-950 bg-blue-500" />
      
      <div className="flex justify-between items-start mb-3 mt-1">
        <div>
          <div className="flex items-center gap-1.5">
            <span className="w-2 h-2 rounded-full bg-blue-500 shadow-[0_0_8px_rgba(59,130,246,0.6)]"></span>
            <div className="text-[10px] uppercase tracking-widest font-semibold text-blue-400">Model Node</div>
            {isBreakpoint && (
              <span className="flex items-center text-[9px] bg-amber-500/20 text-amber-300 px-1.5 py-0.2 rounded-full font-bold border border-amber-500/40">
                <PauseCircle className="w-2.5 h-2.5 mr-0.5" /> BP
              </span>
            )}
          </div>
          <div className="text-neutral-200 text-sm font-mono mt-1 truncate max-w-[200px]" title={data.label}>{data.label || 'AGENT'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-neutral-400 hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      
      <div className="space-y-2 text-xs text-neutral-400">
        <div className="bg-black/40 p-2 rounded text-neutral-300 font-mono text-[10px] border border-neutral-800 break-words">
          <span className="text-blue-500 font-semibold">{data.model || 'qwen-2.5-coder'}</span>
          <div className="mt-1 text-zinc-400 border-t border-white/[0.05] pt-1">
            {data.instruction ? (data.instruction.length > 50 ? data.instruction.substring(0, 50) + '...' : data.instruction) : 'Task execution'}
          </div>
        </div>
        
        {data.logs && data.logs.length > 0 && (
          <div className="mt-2 bg-zinc-950 rounded p-2 border border-zinc-800 font-mono text-[9px] text-zinc-500 max-h-24 overflow-y-auto">
            <div className="flex items-center text-zinc-400 mb-1 border-b border-zinc-800 pb-1">
              <Terminal className="w-3 h-3 mr-1" />
              <span>Execution Trace</span>
            </div>
            {data.logs.map((log, i) => (
              <div key={i} className="mb-0.5 leading-tight">{log}</div>
            ))}
          </div>
        )}
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-zinc-950 bg-blue-500" />
      <Handle type="source" position={Position.Bottom} id="bottom" className="w-3 h-3 border-2 border-zinc-950 bg-blue-500" />
    </div>
  );
};

export default memo(ActionNode);
