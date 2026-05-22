import React, { useEffect } from 'react'
import { Folder, FileText, Plus, Trash2 } from 'lucide-react'
import useStore from '../../store/useStore'
import { clsx } from 'clsx'

const Sidebar = () => {
  const { activeTab, setActiveTab, tree, activeFilePath, setActiveFile, createFile, deleteFile, fetchWorkspace } = useStore()

  useEffect(() => {
    fetchWorkspace()
  }, [fetchWorkspace])

  const renderFileTree = (nodes, currentPath = '') => {
    return nodes.map(item => {
      const itemPath = currentPath ? `${currentPath}/${item.name}` : item.name;
      
      return (
        <div key={itemPath} className="pl-4">
          {item.type === 'dir' || item.type === 'folder' ? (
            <div className="group mt-2 mb-1">
              <div className="flex items-center justify-between">
                <div className="flex items-center text-gray-400">
                  <Folder className="w-4 h-4 mr-2 text-gray-500" />
                  {item.name}
                </div>
                <div className="hidden group-hover:flex items-center space-x-1 pr-2">
                  <button onClick={() => createFile(prompt('New file name:'), false)} className="text-gray-500 hover:text-white"><Plus className="w-3 h-3" /></button>
                  <button onClick={() => deleteFile(itemPath)} className="text-gray-500 hover:text-red-400"><Trash2 className="w-3 h-3" /></button>
                </div>
              </div>
              <div className="border-l border-white/[0.05] ml-2">
                 {renderFileTree(item.children || [], itemPath)}
              </div>
            </div>
          ) : (
            <div 
              onClick={() => setActiveFile(itemPath)}
              className={clsx(
                "flex items-center justify-between group cursor-pointer py-1 px-2 rounded-md transition-colors -ml-2",
                activeFilePath === itemPath ? "bg-white/[0.05] text-white" : "text-gray-500 hover:text-white"
              )}
            >
              <div className="flex items-center">
                <FileText className="w-4 h-4 mr-2 text-gray-600" />
                {item.name}
              </div>
              <button onClick={(e) => { e.stopPropagation(); deleteFile(itemPath); }} className="hidden group-hover:block text-gray-500 hover:text-red-400 pr-2">
                <Trash2 className="w-3 h-3" />
              </button>
            </div>
          )}
        </div>
      )
    })
  }

  return (
    <div className="w-64 flex flex-col border-r z-10 glass-panel border-white/[0.05]">
      {/* Brand / Logo Area */}
      <div className="p-6 border-b border-white/[0.05]">
        <div className="text-white font-semibold tracking-wide flex items-center">
          <span className="w-2 h-2 rounded-full bg-[#ef4444] shadow-[0_0_8px_#ef4444] mr-3 animate-pulse"></span>
          NEXUS IDE
        </div>
      </div>

      {/* Project Files */}
      <div className="p-4 flex-1 overflow-y-auto">
        <div className="flex items-center justify-between mb-4">
          <div className="text-gray-500 text-[10px] font-bold uppercase tracking-widest">Workspace</div>
          <button onClick={() => createFile(prompt('New root folder name:'), true)} className="text-gray-500 hover:text-white">
            <Plus className="w-3 h-3" />
          </button>
        </div>
        <div className="space-y-1 font-mono text-[13px] -ml-4">
          {renderFileTree(tree)}
        </div>
      </div>
    </div>
  )
}

export default Sidebar
