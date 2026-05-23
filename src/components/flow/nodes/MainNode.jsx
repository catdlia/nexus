import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical, Terminal } from 'lucide-react';

const MainNode = ({ data }) => {
  return (
    <div className="relative rounded-2xl bg-zinc-900/90 backdrop-blur-md border border-zinc-700/50 shadow-xl shadow-black/40 p-4 transition-all duration-300 cursor-move group hover:border-emerald-500/50"
         style={{ width: 280 }}>
      <div className="absolute top-0 left-0 right-0 h-1 bg-emerald-500/80 rounded-t-2xl shadow-[0_0_10px_rgba(16,185,129,0.4)]"></div>

      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-zinc-950 bg-emerald-500" />
      <Handle type="target" position={Position.Top} id="top" className="w-3 h-3 border-2 border-zinc-950 bg-emerald-500" />
      
      <div className="flex justify-between items-start mb-3 mt-1">
        <div>
          <div className="flex items-center gap-1.5">
            <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse shadow-[0_0_8px_rgba(16,185,129,0.8)]"></span>
            <div className="text-[10px] uppercase tracking-widest font-semibold text-emerald-400">Input Orchestrator</div>
          </div>
          <div className="text-neutral-200 text-sm font-mono mt-1 truncate max-w-[200px]" title={data.label}>{data.label || 'MAIN_ROUTER'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-neutral-400 hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      
      <div className="space-y-2 text-xs text-neutral-400">
        <div className="bg-black/40 p-2 rounded text-neutral-300 font-mono text-[10px] border border-neutral-800 break-words">
          <span className="text-emerald-500 font-semibold">{data.model || 'gemini-1.5-pro'}</span><br/>
          <div className="mt-1 text-zinc-400 border-t border-white/[0.05] pt-1">
            {data.instruction ? (data.instruction.length > 60 ? data.instruction.substring(0, 60) + '...' : data.instruction) : 'Route tasks'}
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

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-zinc-950 bg-emerald-500" />
      <Handle type="source" position={Position.Bottom} id="bottom" className="w-3 h-3 border-2 border-zinc-950 bg-emerald-500" />
    </div>
  );
};

export default memo(MainNode);
