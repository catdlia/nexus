import React from 'react'
import useStore from '../../store/useStore'

const TopTabs = () => {
  const { activeFilePath } = useStore()
  
  const fileName = activeFilePath ? activeFilePath.split('/').pop() : null;

  return (
    <div className="flex border-b border-white/[0.05] text-[13px] z-20 glass-panel bg-zinc-950">
      {fileName ? (
        <div className="px-6 py-4 flex items-center font-mono border-b-2 border-emerald-500 text-white bg-white/[0.02]">
          <span className="text-emerald-400 mr-2 text-lg leading-none">󰛠</span> {fileName}
        </div>
      ) : (
        <div className="px-6 py-4 flex items-center font-mono text-gray-500">
          Waiting for Execution Trace...
        </div>
      )}
    </div>
  )
}

export default TopTabs
