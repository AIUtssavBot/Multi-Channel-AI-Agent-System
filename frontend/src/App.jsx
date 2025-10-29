// src/App.jsx - Main Application Component

import React, { useState, useEffect } from 'react';
import Orb3D from './components/Orb/Orb3D';
import VoiceInput from './components/Voice/VoiceInput';
import ChatInterface from './components/Interface/ChatInterface';
import DynamicUpload from './components/Interface/DynamicUpload';
import AgentStatus from './components/Interface/AgentStatus';
import { AppProvider } from './context/AppContext';
import './App.css';

function App() {
  const [messages, setMessages] = useState([]);
  const [showUpload, setShowUpload] = useState(false);
  const [activeAgent, setActiveAgent] = useState(null);
  const [isListening, setIsListening] = useState(false);

  const handleMessage = (message) => {
    setMessages(prev => [...prev, message]);
  };

  const handleAgentChange = (agent) => {
    setActiveAgent(agent);
  };

  const handleUploadNeeded = () => {
    setShowUpload(true);
  };

  const handleFileUpload = async (file) => {
    // Handle file upload
    setShowUpload(false);
    // Add upload processing message
    handleMessage({
      type: 'system',
      text: `Processing ${file.name}...`,
      timestamp: new Date()
    });
  };

  return (
    <AppProvider>
      <div className="app-container">
        {/* Animated Background */}
        <div className="bg-gradient"></div>
        <div className="bg-grid"></div>
        
        {/* Main 3D Orb */}
        <div className="orb-container">
          <Orb3D agent={activeAgent} isListening={isListening} />
        </div>
        
        {/* Agent Status Ring */}
        <AgentStatus activeAgent={activeAgent} />
        
        {/* Chat Interface */}
        <ChatInterface messages={messages} />
        
        {/* Voice Input Component */}
        <VoiceInput 
          onMessage={handleMessage}
          onAgentChange={handleAgentChange}
          onUploadNeeded={handleUploadNeeded}
          onListeningChange={setIsListening}
        />
        
        {/* Dynamic File Upload Dialog */}
        {showUpload && (
          <DynamicUpload 
            onClose={() => setShowUpload(false)}
            onUpload={handleFileUpload}
          />
        )}
        
        {/* System Status */}
        <div className="system-status">
          <div className="status-dot"></div>
          <span>JARVIS Online</span>
        </div>
      </div>
    </AppProvider>
  );
}

export default App;