// ============================================================================
// src/components/Interface/ChatInterface.jsx - Chat Display
// ============================================================================

import React, { useEffect, useRef } from 'react';
import { User, Bot } from 'lucide-react';
import './ChatInterface.css';

const ChatInterface = ({ messages }) => {
  const chatEndRef = useRef(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const getAgentColor = (agent) => {
    const colors = {
      research: '#3B82F6',
      code: '#10B981',
      analysis: '#F59E0B',
      creative: '#8B5CF6',
      assistant: '#EC4899'
    };
    return colors[agent] || '#6B7280';
  };

  return (
    <div className="chat-interface">
      <div className="chat-messages">
        {messages.length === 0 ? (
          <div className="welcome-message">
            <h2>Welcome to JARVIS</h2>
            <p>Click the microphone and start speaking</p>
            <div className="quick-commands">
              <span>"Research AI trends"</span>
              <span>"Write Python code"</span>
              <span>"Analyze data"</span>
            </div>
          </div>
        ) : (
          messages.map((msg, index) => (
            <div key={index} className={`message ${msg.type}`}>
              <div className="message-icon">
                {msg.type === 'user' ? (
                  <User size={20} />
                ) : (
                  <Bot size={20} style={{ color: getAgentColor(msg.agent) }} />
                )}
              </div>
              <div className="message-content">
                {msg.agent && (
                  <div className="agent-badge" style={{ 
                    backgroundColor: getAgentColor(msg.agent) + '20',
                    color: getAgentColor(msg.agent)
                  }}>
                    {msg.agent}
                  </div>
                )}
                <p>{msg.text}</p>
                <span className="timestamp">
                  {msg.timestamp?.toLocaleTimeString()}
                </span>
              </div>
            </div>
          ))
        )}
        <div ref={chatEndRef} />
      </div>
    </div>
  );
};

export default ChatInterface;
