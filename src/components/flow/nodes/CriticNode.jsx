import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical, PauseCircle } from 'lucide-react';

const CriticNode = ({ data }) => {
  const isBreakpoint = !!data?.is_breakpoint;

  return (
    <div className={`border rounded-2xl p-4 transition-all duration-300 cursor-move group node-block ${
           isBreakpoint ? 'border-amber-500 shadow-[0_0_30px_rgba(245,158,11,0.35)]' : ''
         }`}
         style={{ 
           width: 240, 
           borderColor: isBreakpoint ? '#f59e0b' : '#ef4444', 
           boxShadow: isBreakpoint 
             ? '0 0 30px -5px rgba(245,158,11,0.35), inset 0 0 10px -5px rgba(245,158,11,0.2)' 
             : '0 0 30px -5px rgba(239,68,68,0.25), inset 0 0 10px -5px rgba(239,68,68,0.12)' 
         }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#ef4444' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="flex items-center gap-1.5">
            <span className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#ef4444' }}>Guardrail</span>
            {isBreakpoint && (
              <span className="flex items-center text-[9px] bg-amber-500/20 text-amber-300 px-1.5 py-0.2 rounded-full font-bold border border-amber-500/40">
                <PauseCircle className="w-2.5 h-2.5 mr-0.5" /> BP
              </span>
            )}
          </div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'EXCEPTION_CHECKER'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="flex flex-col gap-2">
          <div className="text-gray-400 leading-snug">
            Validates output against execution rules. Throws exception if memory leak detected.
          </div>
          <div className="flex justify-between items-center text-[10px] font-mono border-t border-white/[0.05] pt-2 mt-1">
            <span className="text-gray-500">Status</span>
            <span className="text-[#ef4444] font-bold">ERROR_CAUGHT</span>
          </div>
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#ef4444' }} />
    </div>
  );
};

export default memo(CriticNode);
