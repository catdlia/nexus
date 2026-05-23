import React, { useCallback, useRef } from 'react'
import ReactFlow, { 
  Background, 
  Controls, 
  Panel,
  ReactFlowProvider
} from 'reactflow'
import 'reactflow/dist/style.css'
import useStore from '../../store/useStore'
import MainNode from './nodes/MainNode'
import SummaryNode from './nodes/SummaryNode'
import CriticNode from './nodes/CriticNode'
import ActionNode from './nodes/ActionNode'
import NodePalette from './NodePalette'

const nodeTypes = {
  MAIN: MainNode,
  SUMMARY: SummaryNode,
  CRITIC: CriticNode,
  CRITIC_GUARDRAIL: CriticNode,
  ACTION_EXECUTOR: ActionNode,
}

const FlowCanvasInner = () => {
  const reactFlowWrapper = useRef(null)
  const { nodes, edges, onNodesChange, onEdgesChange, onConnect, addNode, activeFilePath, syncGraphToYaml, setFileContentLocally, updateActiveFile, executeWorkflow } = useStore()

  const onDragOver = useCallback((event) => {
    event.preventDefault()
    event.dataTransfer.dropEffect = 'move'
  }, [])

  const onDrop = useCallback(
    (event) => {
      event.preventDefault()

      const type = event.dataTransfer.getData('application/reactflow')
      if (typeof type === 'undefined' || !type) return

      const reactFlowBounds = reactFlowWrapper.current.getBoundingClientRect()
      const position = {
        x: event.clientX - reactFlowBounds.left,
        y: event.clientY - reactFlowBounds.top,
      }

      const newNode = {
        id: `node_${type.toLowerCase()}_${Math.random().toString(36).substring(7)}`,
        type,
        position,
        data: { label: `${type}_AGENT`, instruction: 'New node instruction' },
      }

      addNode(newNode)
    },
    [addNode]
  )

  const handleSyncToYaml = useCallback(() => {
    if (!activeFilePath) return;
    const yaml = syncGraphToYaml()
    setFileContentLocally(yaml)
    updateActiveFile(yaml)
  }, [syncGraphToYaml, setFileContentLocally, updateActiveFile, activeFilePath])

  const handleRunFlow = useCallback(() => {
    if (executeWorkflow) {
       executeWorkflow();
    }
  }, [executeWorkflow])

  return (
    <div className="w-full h-full relative" ref={reactFlowWrapper}>
      <div className="absolute inset-0 pointer-events-none flex items-center justify-center opacity-30 z-0">
        <div className="w-[300px] h-[300px] rounded-full border border-white/[0.05] absolute"></div>
        <div className="w-[500px] h-[500px] rounded-full border border-white/[0.05] absolute"></div>
        <div className="w-[700px] h-[700px] rounded-full border border-white/[0.05] absolute"></div>
      </div>

      <NodePalette />

      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onConnect={onConnect}
        onDragOver={onDragOver}
        onDrop={onDrop}
        nodeTypes={nodeTypes}
        fitView
        className="z-10"
        deleteKeyCode={['Backspace', 'Delete']}
      >
        <Background color="rgba(255,255,255,0.02)" gap={40} />
        
        <Panel position="top-right" className="m-4">
          <div className="border rounded-lg p-1.5 flex space-x-2 shadow-2xl glass-panel border-white/[0.05]">
            <button className="px-4 py-1.5 bg-white/[0.05] hover:bg-white/[0.1] text-white text-xs font-semibold rounded flex items-center transition-colors border border-white/[0.05]"
                    onClick={handleSyncToYaml}>
              Force Sync YAML
            </button>
            <button className="px-4 py-1.5 bg-[#10b981]/20 hover:bg-[#10b981]/40 text-[#10b981] text-xs font-semibold rounded flex items-center transition-colors border border-[#10b981]/30"
                    onClick={handleRunFlow}>
              <span className="mr-2">▶</span> Run Flow
            </button>
          </div>
        </Panel>
      </ReactFlow>
    </div>
  )
}

const FlowCanvas = () => (
    <ReactFlowProvider>
        <FlowCanvasInner />
    </ReactFlowProvider>
)

export default FlowCanvas
