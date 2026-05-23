import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { Activity, CheckCircle2, AlertCircle, Loader2, Server, Shield, BrainCircuit, Combine } from 'lucide-react';
import { clsx } from 'clsx';

// Налаштування стилів для різних ролей
const roleConfig = {
  ORCHESTRATOR: { color: 'text-blue-400', border: 'border-blue-500/50', bg: 'bg-blue-500/10', icon: BrainCircuit },
  EXECUTOR: { color: 'text-emerald-400', border: 'border-emerald-500/50', bg: 'bg-emerald-500/10', icon: Server },
  VALIDATOR: { color: 'text-red-400', border: 'border-red-500/50', bg: 'bg-red-500/10', icon: Shield },
  SYNTHESIZER: { color: 'text-purple-400', border: 'border-purple-500/50', bg: 'bg-purple-500/10', icon: Combine },
  DEFAULT: { color: 'text-gray-400', border: 'border-gray-500/50', bg: 'bg-gray-500/10', icon: Activity }
};

// Налаштування статусів
const statusConfig = {
  completed: { icon: CheckCircle2, color: 'text-emerald-400' },
  failed: { icon: AlertCircle, color: 'text-red-400' },
  processing: { icon: Loader2, color: 'text-amber-400', spin: true },
  idle: { icon: Activity, color: 'text-gray-600' }
};

const UniversalAgentNode = ({ data, selected }) => {
  const role = data?.meta?.role || 'DEFAULT';
  const status = data?.status || 'idle';

  const { color: roleColor, border: roleBorder, bg: roleBg, icon: RoleIcon } = roleConfig[role] || roleConfig.DEFAULT;
  const StatusIcon = statusConfig[status]?.icon || statusConfig.idle.icon;
  const statusIconColor = statusConfig[status]?.color || statusConfig.idle.color;
  const isSpinning = statusConfig[status]?.spin || false;

  return (
    <div className={clsx(
      "rounded-xl p-4 transition-all duration-300 w-[260px] backdrop-blur-md bg-[#0f0f14]/90",
      "border", selected ? `border-white shadow-[0_0_20px_rgba(255,255,255,0.15)]` : roleBorder
    )}>
      {/* Точка входу зверху */}
      <Handle type="target" position={Position.Top} className="w-2 h-2 !bg-gray-500 border-none" />

      {/* Заголовок */}
      <div className="flex justify-between items-start mb-3">
        <div className="flex items-center space-x-2">
          <div className={clsx("p-1.5 rounded-lg", roleBg)}>
            <RoleIcon className={clsx("w-4 h-4", roleColor)} />
          </div>
          <div>
            <div className={clsx("text-[10px] font-bold uppercase tracking-widest", roleColor)}>
              {role}
            </div>
            <div className="text-gray-200 text-xs font-semibold truncate max-w-[140px]">
              {data.label}
            </div>
          </div>
        </div>

        {/* Індикатор статусу */}
        <div title={`Status: ${status}`}>
          <StatusIcon className={clsx("w-4 h-4", statusIconColor, isSpinning && "animate-spin")} />
        </div>
      </div>

      {/* Тіло з мета-даними */}
      <div className="bg-black/40 rounded border border-white/5 p-2 space-y-1.5 text-[11px] font-mono">
        <div className="flex justify-between">
          <span className="text-gray-500">Model:</span>
          <span className="text-gray-300 truncate max-w-[120px]">{data?.meta?.model || 'N/A'}</span>
        </div>
        <div className="flex justify-between">
          <span className="text-gray-500">Tokens:</span>
          <span className="text-gray-300">{data?.meta?.tokens_used || 0}</span>
        </div>
      </div>

      {/* Точка виходу знизу */}
      <Handle type="source" position={Position.Bottom} className="w-2 h-2 !bg-gray-500 border-none" />
    </div>
  );
};

export default memo(UniversalAgentNode);