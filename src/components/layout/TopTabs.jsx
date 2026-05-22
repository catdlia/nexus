import React from 'react'
import useStore from '../../store/useStore'
import { clsx } from 'clsx'

const TopTabs = () => {
  const { activeTab, setActiveTab, activeFilePath } = useStore()
  
  const fileName = activeFilePath ? activeFilePath.split('/').pop() : null;

  return (
    <div className="flex border-b border-white/[0.05] text-[13px] z-20 glass-panel">
      {fileName ? (
        <div 
          onClick={() => setActiveTab(activeTab === 'graph' ? 'code' : 'graph')}
          className={clsx(
            "px-6 py-4 cursor-pointer flex items-center font-mono border-b-2 transition-all",
            "border-[#10b981] text-white bg-white/[0.02]"
          )}
        >
          <span className="text-green-400 mr-2 text-lg leading-none">󰛠</span> {fileName} ({activeTab.toUpperCase()})
        </div>
      ) : (
        <div className="px-6 py-4 flex items-center font-mono text-gray-500">
          No file selected
        </div>
      )}
    </div>
  )
}

export default TopTabs
