import React from 'react';
import { Handle, Position } from 'reactflow';
import { PauseCircle } from 'lucide-react';

const UniversalAgentNode = ({ data }) => {
  const { label, meta } = data;
  const role = meta?.role || 'AGENT';
  const isBreakpoint = !!data?.is_breakpoint;

  // Алгебраїчне визначення станів та стилів
  const roleStyles = {
    ORCHESTRATOR: 'border-blue-500 bg-blue-900/20 text-blue-300',
    EXECUTOR: 'border-emerald-500 bg-emerald-900/20 text-emerald-300',
    VALIDATOR: 'border-red-500 bg-red-900/20 text-red-300',
    SYNTHESIZER: 'border-purple-500 bg-purple-900/20 text-purple-300',
    DEFAULT: 'border-gray-500 bg-gray-900/20 text-gray-300'
  };

  const currentStyle = isBreakpoint
    ? 'border-amber-500 bg-amber-950/30 text-amber-300 shadow-[0_0_20px_rgba(245,158,11,0.25)]'
    : (roleStyles[role] || roleStyles.DEFAULT);

  return (
    <div className={`px-4 py-3 rounded-lg border-2 backdrop-blur-md min-w-[220px] shadow-lg ${currentStyle}`}>
      <Handle type="target" position={Position.Top} className="w-2 h-2 !bg-gray-400 border-none" />

      <div className="flex flex-col">
        <div className="flex items-center justify-between">
          <span className="text-[10px] font-bold tracking-wider opacity-70">{role}</span>
          {isBreakpoint && (
            <span className="flex items-center text-[9px] bg-amber-500/20 text-amber-300 px-1.5 py-0.2 rounded-full font-bold border border-amber-500/40">
              <PauseCircle className="w-2.5 h-2.5 mr-0.5" /> BP
            </span>
          )}
        </div>
        <span className="text-sm font-semibold mt-1 text-white">{label}</span>
      </div>

      <div className="mt-3 pt-2 border-t border-current/20 flex flex-col gap-1 text-xs opacity-90">
        <div className="flex justify-between">
          <span>Model:</span>
          <span className="font-mono">{meta?.model || 'N/A'}</span>
        </div>
        <div className="flex justify-between">
          <span>Tokens:</span>
          <span className="font-mono">{meta?.tokens_used || 0}</span>
        </div>
      </div>

      <Handle type="source" position={Position.Bottom} className="w-2 h-2 !bg-gray-400 border-none" />
    </div>
  );
};

export default UniversalAgentNode;