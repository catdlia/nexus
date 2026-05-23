import React from 'react'
import Sidebar from './components/layout/Sidebar'
import CopilotPanel from './components/layout/CopilotPanel'
import ProjectDashboard from './components/layout/ProjectDashboard'
import useStore from './store/useStore'
import FlowCanvas from './components/flow/FlowCanvas'
import { clsx } from 'clsx'

function App() {
  const { notifications, activeProjectId } = useStore()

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

  // Workspace View
  return (
    <div className="flex h-screen w-full overflow-hidden select-none bg-[#0A0A0E] text-sm text-gray-300 relative">
      {/* Sidebar - Fixed width w-64 */}
      <aside className="w-64 shrink-0 flex flex-col border-r border-white/[0.05] z-10">
        <Sidebar />
      </aside>

      {/* Main Content - Flexible flex-1 relative */}
      <main className="flex-1 relative overflow-hidden bg-[#0A0A0E]">
        <div className="absolute inset-0">
          <FlowCanvas />
        </div>
      </main>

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
