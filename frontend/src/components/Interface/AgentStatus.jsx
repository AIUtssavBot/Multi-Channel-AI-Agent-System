// ============================================================================
// src/components/Interface/AgentStatus.jsx - Agent Activity Ring
// ============================================================================

import React from 'react';
import './AgentStatus.css';

const AgentStatus = ({ activeAgent }) => {
  const agents = [
    { id: 'research', name: 'Research', color: '#3B82F6', icon: '🔍' },
    { id: 'code', name: 'Code', color: '#10B981', icon: '💻' },
    { id: 'analysis', name: 'Analysis', color: '#F59E0B', icon: '📊' },
    { id: 'creative', name: 'Creative', color: '#8B5CF6', icon: '✨' },
    { id: 'assistant', name: 'Assistant', color: '#EC4899', icon: '📅' }
  ];

  const angleStep = 360 / agents.length;

  return (
    <div className="agent-status-ring">
      {agents.map((agent, index) => {
        const angle = index * angleStep;
        const isActive = activeAgent === agent.id;
        
        return (
          <div
            key={agent.id}
            className={`agent-node ${isActive ? 'active' : ''}`}
            style={{
              transform: `rotate(${angle}deg) translateY(-180px) rotate(-${angle}deg)`,
              borderColor: agent.color
            }}
          >
            <div 
              className="agent-dot"
              style={{ backgroundColor: agent.color }}
            >
              <span>{agent.icon}</span>
            </div>
            <span className="agent-label">{agent.name}</span>
            {isActive && (
              <div 
                className="active-pulse"
                style={{ backgroundColor: agent.color }}
              />
            )}
          </div>
        );
      })}
    </div>
  );
};

export default AgentStatus;