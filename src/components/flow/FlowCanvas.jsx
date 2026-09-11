import React, { useCallback, useRef } from 'react';
import ReactFlow, { Background, Controls, MiniMap, ReactFlowProvider } from 'reactflow';
import 'reactflow/dist/style.css';
import useStore from '../../store/useStore';
import UniversalAgentNode from './nodes/UniversalAgentNode';
import MainNode from './nodes/MainNode';
import CriticNode from './nodes/CriticNode';
import SummaryNode from './nodes/SummaryNode';
import ActionNode from './nodes/ActionNode';

const nodeTypes = {
  customNode: UniversalAgentNode,
  main: MainNode,
  MAIN: MainNode,
  critic: CriticNode,
  CRITIC: CriticNode,
  CRITIC_GUARDRAIL: CriticNode,
  summary: SummaryNode,
  SUMMARY: SummaryNode,
  action: ActionNode,
  ACTION: ActionNode,
  ACTION_EXECUTOR: ActionNode,
  model: ActionNode,
  MODEL: ActionNode,
};

const FlowCanvasInner = () => {
  const reactFlowWrapper = useRef(null);

  const nodes = useStore((state) => state.nodes) || [];
  const edges = useStore((state) => state.edges) || [];
  const onNodesChange = useStore((state) => state.onNodesChange);
  const onEdgesChange = useStore((state) => state.onEdgesChange);
  const onConnect = useStore((state) => state.onConnect);

  const setSelectedNode = useStore((state) => state.setSelectedNode);
  const setSelectedEdge = useStore((state) => state.setSelectedEdge);

  const onNodeClick = useCallback((event, node) => {
    if (typeof setSelectedNode === 'function') setSelectedNode(node.id);
  }, [setSelectedNode]);

  const onEdgeClick = useCallback((event, edge) => {
    if (typeof setSelectedEdge === 'function') setSelectedEdge(edge.id);
  }, [setSelectedEdge]);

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
        onConnect={onConnect}
        onNodeClick={onNodeClick}
        onEdgeClick={onEdgeClick}
        onPaneClick={onPaneClick}
        nodeTypes={nodeTypes}
        fitView
        className="z-10"
      >
        <Background color="rgba(255,255,255,0.03)" gap={32} size={1} />
        <Controls className="!bg-[#15151e] !border-white/10 !rounded-lg overflow-hidden [&>button]:!border-white/10 [&>button]:!fill-gray-300" />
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