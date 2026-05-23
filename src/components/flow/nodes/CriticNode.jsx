import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical } from 'lucide-react';

const CriticNode = ({ data }) => {
  return (
    <div className="relative rounded-2xl bg-zinc-900/90 backdrop-blur-md border border-zinc-700/50 shadow-xl shadow-black/40 p-4 transition-all duration-300 cursor-move group hover:border-red-500/50"
         style={{ width: 250 }}>
      <div className="absolute top-0 left-0 right-0 h-1 bg-red-500/80 rounded-t-2xl shadow-[0_0_10px_rgba(239,68,68,0.4)]"></div>

      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-zinc-950 bg-red-500" />
      
      <div className="flex justify-between items-start mb-3 mt-1">
        <div>
          <div className="flex items-center gap-1.5">
            <span className="w-2 h-2 rounded-full bg-red-500 shadow-[0_0_8px_rgba(239,68,68,0.6)]"></span>
            <div className="text-[10px] uppercase tracking-widest font-semibold text-red-400">Guardrail Critic</div>
          </div>
          <div className="text-neutral-200 text-sm font-mono mt-1 truncate max-w-[180px]" title={data.label}>{data.label || 'EXCEPTION_CHECKER'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-neutral-400 hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      
      <div className="space-y-2 text-xs text-neutral-400">
        <div className="bg-black/40 p-2 rounded text-neutral-300 font-mono text-[11px] border border-neutral-800 break-words">
          <span className="text-zinc-500">model:</span> {data.model || 'gemini-1.5-flash'}<br/>
          <span className="text-zinc-500">instruction:</span> {data.instruction ? (data.instruction.length > 35 ? data.instruction.substring(0, 35) + '...' : data.instruction) : 'Validate output'}
        </div>
        <div className="flex justify-between items-center text-[10px] font-mono border-t border-white/[0.05] pt-2 mt-2">
          <span className="text-neutral-500">Status</span>
          <span className="text-red-400 font-bold">STRICT_MODE</span>
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-zinc-950 bg-red-500" />
    </div>
  );
};

export default memo(CriticNode);
