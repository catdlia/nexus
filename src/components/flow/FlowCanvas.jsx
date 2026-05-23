import React, { useCallback, useRef } from 'react';
import ReactFlow, { Background, ReactFlowProvider } from 'reactflow';
import 'reactflow/dist/style.css';
import useStore from '../../store/useStore';
import UniversalAgentNode from './nodes/UniversalAgentNode';

const nodeTypes = {
  universal: UniversalAgentNode
};

const FlowCanvasInner = () => {
  const reactFlowWrapper = useRef(null);

  // ВИПРАВЛЕНО: Тепер беремо дані з об'єкта traceGraph
  const nodes = useStore((state) => state.traceGraph?.nodes) || [];
  const edges = useStore((state) => state.traceGraph?.edges) || [];

  const onNodesChange = useStore((state) => state.onNodesChange);
  const onEdgesChange = useStore((state) => state.onEdgesChange);

  const onNodeClick = useCallback((event, node) => {
    useStore.getState().setSelectedNode(node.id);
  }, []);

  const onEdgeClick = useCallback((event, edge) => {
    useStore.getState().setSelectedEdge(edge.id);
  }, []);

  const onPaneClick = useCallback(() => {
    useStore.setState({ selectedNodeData: null, selectedEdgeData: null });
  }, []);

  return (
    <div className="w-full h-full relative" ref={reactFlowWrapper}>
      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onNodeClick={onNodeClick}
        onEdgeClick={onEdgeClick}
        onPaneClick={onPaneClick}
        nodeTypes={nodeTypes}
        fitView
        className="z-10"
      >
        <Background color="rgba(255,255,255,0.02)" gap={40} />
      </ReactFlow>
    </div>
  );
};

const FlowCanvas = () => (
    <ReactFlowProvider>
        <FlowCanvasInner />
    </ReactFlowProvider>
);

export default FlowCanvas;