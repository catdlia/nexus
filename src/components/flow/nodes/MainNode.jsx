import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical, PauseCircle } from 'lucide-react';

const MainNode = ({ data }) => {
  const isBreakpoint = !!data?.is_breakpoint;

  return (
    <div className={`border rounded-2xl p-4 transition-all duration-300 cursor-move group hover:border-opacity-50 node-block ${
           isBreakpoint ? 'border-amber-500/70 shadow-[0_0_20px_rgba(245,158,11,0.25)]' : ''
         }`}
         style={{ width: 250, borderColor: isBreakpoint ? '#f59e0b' : 'rgba(255,255,255,0.05)' }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#10b981' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="flex items-center gap-1.5">
            <span className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#10b981' }}>Orchestrator</span>
            {isBreakpoint && (
              <span className="flex items-center text-[9px] bg-amber-500/20 text-amber-300 px-1.5 py-0.2 rounded-full font-bold border border-amber-500/40">
                <PauseCircle className="w-2.5 h-2.5 mr-0.5" /> BP
              </span>
            )}
          </div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'MAIN_ROUTER'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="bg-black/30 p-2 rounded text-gray-300 font-mono text-[11px] border border-white/[0.02]">
          model: {data.model || 'gemini-2.5-flash'}<br/>
          tokens_out: 4096
        </div>
        <div className="flex items-center text-[#10b981] mt-2 bg-[#10b981]/10 px-2 py-1 rounded w-fit border border-[#10b981]/20">
          <span className="w-1.5 h-1.5 rounded-full bg-[#10b981] animate-pulse mr-2"></span>
          Listening...
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#10b981' }} />
    </div>
  );
};

export default memo(MainNode);
