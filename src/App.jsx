import React, { useEffect } from 'react'
import Sidebar from './components/layout/Sidebar'
import TopTabs from './components/layout/TopTabs'
import CopilotPanel from './components/layout/CopilotPanel'
import MonacoWrapper from './components/editor/MonacoWrapper'
import useStore from './store/useStore'
import FlowCanvas from './components/flow/FlowCanvas'
import { clsx } from 'clsx'

function App() {
  const { activeTab, activeFilePath, notifications } = useStore()

  return (
    <div className="flex h-screen w-full overflow-hidden select-none grid-bg text-sm text-gray-300 relative">
      <Sidebar />
      <div className="flex-1 flex flex-col relative z-0">
        <TopTabs />
        <div className="flex-1 relative overflow-hidden">
          {!activeFilePath ? (
            <div className="absolute inset-0 flex items-center justify-center">
               <span className="text-gray-500">Select a file from the workspace</span>
            </div>
          ) : activeTab === 'code' ? (
            <div className="absolute inset-0 p-4">
              <MonacoWrapper />
            </div>
          ) : (
            <div className="absolute inset-0">
               <FlowCanvas />
            </div>
          )}
        </div>
      </div>
      <CopilotPanel />
      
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
