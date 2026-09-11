import React from 'react'
import Sidebar from './components/layout/Sidebar'
import CopilotPanel from './components/layout/CopilotPanel'
import ProjectDashboard from './components/layout/ProjectDashboard'
import FlowCanvas from './components/flow/FlowCanvas'
import BrainstormingStepper from './components/layout/BrainstormingStepper'
import ConfigPanel from './components/layout/ConfigPanel'
import DynamicWidgetRenderer from './components/widgets/DynamicWidgetRenderer'
import useStore from './store/useStore'
import { clsx } from 'clsx'
import { Network, Brain, Settings, BarChart2 } from 'lucide-react'

function App() {
  const { notifications, activeProjectId, activeTab, setActiveTab, isThinking, executionStatus } = useStore()

  // If no project is active, show the Dashboard
  if (!activeProjectId) {
    return (
      <div className="h-screen w-full select-none bg-[#0A0A0E] overflow-hidden">
        <ProjectDashboard />
        
        {/* Toast Notifications */}
        <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-50 flex flex-col items-center space-y-2 pointer-events-none">
          {notifications.map((n) => (
            <div key={n.id} className={clsx(
              "px-4 py-2 rounded-md shadow-lg font-mono text-xs text-white",
              n.type === 'error' ? "bg-red-500/80 border border-red-400" :
              n.type === 'success' ? "bg-green-500/80 border border-green-400" :
              "bg-blue-500/80 border border-blue-400"
            )}>
               {n.message}
            </div>
          ))}
        </div>
      </div>
    );
  }

  const tabs = [
    { id: 'canvas', label: 'Canvas IDE', icon: Network },
    { id: 'consensus', label: 'Consensus Zoo', icon: Brain, badge: isThinking ? 'Live' : null },
    { id: 'config', label: 'Configuration', icon: Settings },
    { id: 'widget', label: 'Analytics Widget', icon: BarChart2 }
  ]

  return (
    <div className="flex h-screen w-full overflow-hidden select-none bg-[#0A0A0E] text-sm text-gray-300 relative">
      {/* Sidebar - Fixed width w-64 */}
      <aside className="w-64 shrink-0 flex flex-col border-r border-white/[0.05] z-10">
        <Sidebar />
      </aside>

      {/* Main Content Area with Top Navigation Tabs */}
      <div className="flex-1 flex flex-col overflow-hidden bg-[#0A0A0E]">
        {/* Top Navigation Tab Bar */}
        <header className="h-12 shrink-0 border-b border-white/[0.06] bg-black/40 px-4 flex items-center justify-between z-20 backdrop-blur-md">
          <div className="flex items-center space-x-1">
            {tabs.map((tab) => {
              const Icon = tab.icon;
              const isActive = activeTab === tab.id;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={clsx(
                    "flex items-center space-x-2 px-3.5 py-1.5 rounded-lg text-xs font-medium transition-all",
                    isActive
                      ? "bg-white/[0.08] text-white border border-white/10 shadow-sm"
                      : "text-gray-400 hover:text-gray-200 hover:bg-white/[0.03]"
                  )}
                >
                  <Icon className={clsx("w-3.5 h-3.5", isActive ? "text-blue-400" : "text-gray-500")} />
                  <span>{tab.label}</span>
                  {tab.badge && (
                    <span className="text-[10px] bg-blue-500/20 text-blue-300 px-1.5 py-0.2 rounded-full font-mono animate-pulse">
                      {tab.badge}
                    </span>
                  )}
                </button>
              );
            })}
          </div>

          <div className="flex items-center space-x-3 text-xs font-mono text-gray-400">
            <span className="flex items-center gap-1.5">
              <span className={clsx(
                "w-2 h-2 rounded-full",
                executionStatus === 'processing' ? "bg-blue-400 animate-ping" :
                executionStatus === 'completed' ? "bg-emerald-400" :
                executionStatus === 'paused' ? "bg-amber-400" : "bg-gray-500"
              )}></span>
              <span className="text-[11px] uppercase tracking-wider">{executionStatus}</span>
            </span>
          </div>
        </header>

        {/* Tab Viewport */}
        <main className="flex-1 relative overflow-hidden bg-[#0A0A0E]">
          {activeTab === 'canvas' && (
            <div className="absolute inset-0">
              <FlowCanvas />
            </div>
          )}
          {activeTab === 'consensus' && (
            <div className="absolute inset-0">
              <BrainstormingStepper />
            </div>
          )}
          {activeTab === 'config' && (
            <div className="absolute inset-0">
              <ConfigPanel />
            </div>
          )}
          {activeTab === 'widget' && (
            <div className="absolute inset-0">
              <DynamicWidgetRenderer />
            </div>
          )}
        </main>
      </div>

      {/* CopilotPanel - Fixed width w-[340px] shrink-0 */}
      <aside className="w-[340px] shrink-0 flex flex-col border-l border-white/[0.05] z-10">
        <CopilotPanel />
      </aside>
      
      {/* Toast Notifications */}
      <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-50 flex flex-col items-center space-y-2 pointer-events-none">
        {notifications?.map((n) => (
          <div key={n.id} className={clsx(
            "px-4 py-2 rounded-md shadow-lg font-mono text-xs text-white",
            n.type === 'error' ? "bg-red-500/80 border border-red-400" :
            n.type === 'success' ? "bg-green-500/80 border border-green-400" :
            "bg-blue-500/80 border border-blue-400"
          )}>
             {n.message}
          </div>
        ))}
      </div>
    </div>
  )
}

export default App
