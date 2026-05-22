import React from 'react'

const NodePalette = () => {
  const onDragStart = (event, nodeType) => {
    event.dataTransfer.setData('application/reactflow', nodeType)
    event.dataTransfer.effectAllowed = 'move'
  }

  return (
    <div className="absolute top-20 left-4 z-20 flex flex-col space-y-2 p-2 rounded-xl glass-panel shadow-2xl border-white/[0.05]">
      <div className="text-gray-500 text-[10px] font-bold uppercase tracking-widest mb-1 text-center">Nodes</div>
      
      <div 
        className="cursor-grab hover:bg-white/[0.05] p-2 rounded-lg border border-transparent hover:border-[#10b981]/50 transition-all flex items-center justify-center"
        onDragStart={(event) => onDragStart(event, 'MAIN')} draggable
      >
        <div className="w-8 h-8 rounded-md bg-black/40 border border-[#10b981] flex items-center justify-center">
            <div className="w-3 h-3 bg-[#10b981] rounded-sm"></div>
        </div>
      </div>

      <div 
        className="cursor-grab hover:bg-white/[0.05] p-2 rounded-lg border border-transparent hover:border-[#eab308]/50 transition-all flex items-center justify-center"
        onDragStart={(event) => onDragStart(event, 'SUMMARY')} draggable
      >
        <div className="w-8 h-8 rounded-md bg-black/40 border border-[#eab308] flex items-center justify-center">
             <div className="w-3 h-3 bg-[#eab308] rounded-sm"></div>
        </div>
      </div>

      <div 
        className="cursor-grab hover:bg-white/[0.05] p-2 rounded-lg border border-transparent hover:border-[#ef4444]/50 transition-all flex items-center justify-center"
        onDragStart={(event) => onDragStart(event, 'CRITIC')} draggable
      >
        <div className="w-8 h-8 rounded-md bg-black/40 border border-[#ef4444] flex items-center justify-center">
             <div className="w-3 h-3 bg-[#ef4444] rounded-sm"></div>
        </div>
      </div>

    </div>
  )
}

export default NodePalette
