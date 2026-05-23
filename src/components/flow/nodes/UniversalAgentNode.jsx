import React from 'react';
import { Handle, Position } from 'reactflow';

const UniversalAgentNode = ({ data }) => {
  const { label, meta } = data;
  const role = meta?.role || 'AGENT';

  // Алгебраїчне визначення станів та стилів
  const roleStyles = {
    ORCHESTRATOR: 'border-blue-500 bg-blue-900/20 text-blue-300',
    EXECUTOR: 'border-emerald-500 bg-emerald-900/20 text-emerald-300',
    VALIDATOR: 'border-red-500 bg-red-900/20 text-red-300',
    SYNTHESIZER: 'border-purple-500 bg-purple-900/20 text-purple-300',
    DEFAULT: 'border-gray-500 bg-gray-900/20 text-gray-300'
  };

  const currentStyle = roleStyles[role] || roleStyles.DEFAULT;

  return (
    <div className={`px-4 py-3 rounded-lg border-2 backdrop-blur-md min-w-[220px] shadow-lg ${currentStyle}`}>
      <Handle type="target" position={Position.Top} className="w-2 h-2 !bg-gray-400 border-none" />

      <div className="flex flex-col">
        <span className="text-[10px] font-bold tracking-wider opacity-70">{role}</span>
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