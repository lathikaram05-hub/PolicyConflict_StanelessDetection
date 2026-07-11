import React from 'react';
import ReactFlow, { MiniMap, Controls, Background, useNodesState, useEdgesState } from 'reactflow';
import 'reactflow/dist/style.css';

const initialNodes = [
  { id: '1', position: { x: 300, y: 50 }, data: { label: 'ISO 27001' }, type: 'input', style: { background: '#f8fafc', border: '1px solid #cbd5e1', fontWeight: 'bold' } },
  { id: '2', position: { x: 100, y: 150 }, data: { label: 'Password Policy v2' }, style: { background: '#eff6ff', border: '1px solid #bfdbfe' } },
  { id: '3', position: { x: 500, y: 150 }, data: { label: 'Encryption Standard' }, style: { background: '#eff6ff', border: '1px solid #bfdbfe' } },
  { id: '4', position: { x: 300, y: 250 }, data: { label: 'Conflict: Minimum Length' }, style: { background: '#fef2f2', border: '1px solid #fecaca', color: '#b91c1c', fontWeight: 'bold' } },
  { id: '5', position: { x: 100, y: 350 }, data: { label: 'Requires 8 chars' }, type: 'output' },
  { id: '6', position: { x: 500, y: 350 }, data: { label: 'Requires 12 chars' }, type: 'output' },
];

const initialEdges = [
  { id: 'e1-2', source: '1', target: '2', animated: true, label: 'Governs' },
  { id: 'e1-3', source: '1', target: '3', animated: true, label: 'Governs' },
  { id: 'e2-4', source: '2', target: '4', style: { stroke: '#ef4444', strokeWidth: 2 } },
  { id: 'e3-4', source: '3', target: '4', style: { stroke: '#ef4444', strokeWidth: 2 } },
  { id: 'e4-5', source: '4', target: '5', style: { stroke: '#94a3b8', strokeDasharray: '5,5' } },
  { id: 'e4-6', source: '4', target: '6', style: { stroke: '#94a3b8', strokeDasharray: '5,5' } },
];

export default function Graph() {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);

  return (
    <div className="p-8 h-[calc(100vh-2rem)] flex flex-col">
      <div className="mb-8 flex justify-between items-end">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Knowledge Graph</h1>
          <p className="text-muted-foreground mt-2">Interactive visualization of policy dependencies and conflicts.</p>
        </div>
      </div>
      
      <div className="card-premium flex-1 relative overflow-hidden bg-white shadow-sm border border-border">
        <ReactFlow
          nodes={nodes}
          edges={edges}
          onNodesChange={onNodesChange}
          onEdgesChange={onEdgesChange}
          fitView
          attributionPosition="bottom-right"
        >
          <Controls className="bg-white border-border shadow-sm" />
          <MiniMap nodeStrokeColor={(n) => {
              if (n.style?.background) return n.style.background as string;
              return '#eee';
            }} 
            nodeColor={(n) => {
              if (n.style?.background) return n.style.background as string;
              return '#fff';
            }}
          />
          <Background gap={16} size={1} color="#f1f5f9" />
        </ReactFlow>
      </div>
    </div>
  );
}
