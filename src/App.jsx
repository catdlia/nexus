import React from 'react'
import Sidebar from './components/layout/Sidebar'
import TopTabs from './components/layout/TopTabs'
import CopilotPanel from './components/layout/CopilotPanel'
import MonacoWrapper from './components/editor/MonacoWrapper'
import useStore from './store/useStore'
import FlowCanvas from './components/flow/FlowCanvas'
import { clsx } from 'clsx'

function App() {
  const { activeFilePath, notifications } = useStore()

  return (
    <div className="flex h-screen w-full overflow-hidden select-none grid-bg text-sm text-gray-300 relative">
      <Sidebar />
      <div className="flex-1 flex flex-col relative z-0">
        <TopTabs />
        <div className="flex-1 relative overflow-hidden">
          {!activeFilePath ? (
            <div className="absolute inset-0 flex items-center justify-center">
               <span className="text-gray-500 font-mono">Select a workflow YAML from the workspace</span>
            </div>
          ) : (
            <div className="absolute inset-0 flex">
               {/* Left Pane: Post-Execution Graph */}
               <div className="flex-1 border-r border-white/[0.05] relative bg-black/40">
                 <FlowCanvas />
               </div>
               
               {/* Right Pane: Generated YAML Config */}
               <div className="w-[450px] flex-shrink-0 flex flex-col bg-zinc-950/80 backdrop-blur-md">
                 <div className="px-4 py-3 border-b border-white/[0.05] bg-black/40 flex justify-between items-center">
                    <div className="text-[10px] uppercase tracking-widest text-emerald-500 font-bold flex items-center gap-2">
                       <span className="w-2 h-2 rounded-full bg-emerald-500 shadow-[0_0_8px_rgba(16,185,129,0.8)]"></span>
                       Generated YAML Pipeline
                    </div>
                 </div>
                 <div className="flex-1 relative p-2">
                   <MonacoWrapper />
                 </div>
               </div>
            </div>
          )}
        </div>
      </div>
      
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
  )
}

export default App
