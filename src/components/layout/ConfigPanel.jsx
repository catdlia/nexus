import React, { useEffect, useState } from 'react';
import useStore from '../../store/useStore';
import { CopilotAPI } from '../../api/services';
import { Settings, Shield, Wrench, MessageSquare } from 'lucide-react';

const ConfigPanel = () => {
  const { addNotification } = useStore();
  const [tools, setTools] = useState([]);
  const [config, setConfig] = useState({
    systemPrompt: "You are a helpful AI assistant.",
    enabledTools: [],
    guardrails: {
      blockInjections: true,
      requireApproval: false
    }
  });

  useEffect(() => {
    const fetchTools = async () => {
      try {
        const data = await CopilotAPI.getTools();
        setTools(data);
        setConfig(prev => ({ ...prev, enabledTools: data.map(t => t.name) }));
      } catch (e) {
        console.error("Failed to fetch tools", e);
      }
    };
    fetchTools();
  }, []);

  const handleToggleTool = (name) => {
    setConfig(prev => ({
      ...prev,
      enabledTools: prev.enabledTools.includes(name)
        ? prev.enabledTools.filter(t => t !== name)
        : [...prev.enabledTools, name]
    }));
  };

  const handleSave = () => {
    addNotification("Configuration saved locally (Demo mode)", "success");
    console.log("Saving config:", config);
  };

  return (
    <div className="flex flex-col h-full bg-[#0A0A0E] text-white p-6 overflow-y-auto border-l border-white/10">
      <div className="flex items-center gap-2 mb-8">
        <Settings className="w-5 h-5 text-blue-400" />
        <h2 className="text-xl font-bold">Agent Configuration</h2>
      </div>

      {/* System Prompt */}
      <div className="mb-8">
        <div className="flex items-center gap-2 mb-3 text-sm font-semibold text-gray-400">
          <MessageSquare className="w-4 h-4" />
          SYSTEM PROMPT
        </div>
        <textarea
          value={config.systemPrompt}
          onChange={(e) => setConfig({ ...config, systemPrompt: e.target.value })}
          className="w-full h-32 bg-white/[0.02] border border-white/10 rounded-lg p-3 text-sm focus:outline-none focus:border-blue-500/50 transition-colors resize-none"
          placeholder="Define the agent's behavior..."
        />
      </div>

      {/* Tools */}
      <div className="mb-8">
        <div className="flex items-center gap-2 mb-3 text-sm font-semibold text-gray-400">
          <Wrench className="w-4 h-4" />
          AVAILABLE TOOLS
        </div>
        <div className="space-y-2">
          {tools.map(tool => (
            <div 
              key={tool.name}
              onClick={() => handleToggleTool(tool.name)}
              className={`flex items-center justify-between p-3 rounded-lg border transition-all cursor-pointer ${
                config.enabledTools.includes(tool.name) 
                  ? 'bg-blue-500/10 border-blue-500/30' 
                  : 'bg-white/[0.02] border-white/5 opacity-50'
              }`}
            >
              <div>
                <div className="text-sm font-medium">{tool.name}</div>
                <div className="text-xs text-gray-500 line-clamp-1">{tool.description}</div>
              </div>
              <div className={`w-2 h-2 rounded-full ${config.enabledTools.includes(tool.name) ? 'bg-blue-400' : 'bg-gray-600'}`} />
            </div>
          ))}
        </div>
      </div>

      {/* Guardrails */}
      <div className="mb-8">
        <div className="flex items-center gap-2 mb-3 text-sm font-semibold text-gray-400">
          <Shield className="w-4 h-4" />
          SAFETY GUARDRAILS
        </div>
        <div className="space-y-4">
          <label className="flex items-center justify-between cursor-pointer group">
            <span className="text-sm text-gray-300 group-hover:text-white transition-colors">
              Block Prompt Injections
            </span>
            <input 
              type="checkbox"
              checked={config.guardrails.blockInjections}
              onChange={() => setConfig({
                ...config,
                guardrails: { ...config.guardrails, blockInjections: !config.guardrails.blockInjections }
              })}
              className="w-4 h-4 rounded border-white/10 bg-white/5 text-blue-500 focus:ring-offset-0 focus:ring-0"
            />
          </label>
          <label className="flex items-center justify-between cursor-pointer group">
            <span className="text-sm text-gray-300 group-hover:text-white transition-colors">
              Human-in-the-loop Approval
            </span>
            <input 
              type="checkbox"
              checked={config.guardrails.requireApproval}
              onChange={() => setConfig({
                ...config,
                guardrails: { ...config.guardrails, requireApproval: !config.guardrails.requireApproval }
              })}
              className="w-4 h-4 rounded border-white/10 bg-white/5 text-blue-500 focus:ring-offset-0 focus:ring-0"
            />
          </label>
        </div>
      </div>

      <button
        onClick={handleSave}
        className="mt-auto w-full bg-blue-600 hover:bg-blue-500 text-white font-bold py-3 rounded-lg transition-all shadow-lg shadow-blue-900/20 active:scale-[0.98]"
      >
        Deploy Update
      </button>
    </div>
  );
};

export default ConfigPanel;
