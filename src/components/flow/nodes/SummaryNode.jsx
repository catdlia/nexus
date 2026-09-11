import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical, PauseCircle } from 'lucide-react';

const SummaryNode = ({ data }) => {
  const isBreakpoint = !!data?.is_breakpoint;

  return (
    <div className={`border rounded-2xl p-4 transition-all duration-300 cursor-move group hover:border-opacity-50 node-block ${
           isBreakpoint ? 'border-amber-500 shadow-[0_0_20px_rgba(245,158,11,0.25)]' : ''
         }`}
         style={{ width: 220, borderColor: isBreakpoint ? '#f59e0b' : 'rgba(255,255,255,0.05)' }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#eab308' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="flex items-center gap-1.5">
            <span className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#eab308' }}>Reflector</span>
            {isBreakpoint && (
              <span className="flex items-center text-[9px] bg-amber-500/20 text-amber-300 px-1.5 py-0.2 rounded-full font-bold border border-amber-500/40">
                <PauseCircle className="w-2.5 h-2.5 mr-0.5" /> BP
              </span>
            )}
          </div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'SUMMARY_AGENT'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="text-gray-400">Extracts key insights and compresses context.</div>
        <div className="mt-2 text-[10px] font-mono text-gray-500 bg-white/[0.02] p-1.5 rounded border border-white/[0.05]">
          mode: &gt;attentive
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#eab308' }} />
    </div>
  );
};

export default memo(SummaryNode);
