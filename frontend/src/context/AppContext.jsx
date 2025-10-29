// ============================================================================
// src/context/AppContext.jsx - Global State
// ============================================================================

import React, { createContext, useContext, useState } from 'react';

const AppContext = createContext();

export const useApp = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useApp must be used within AppProvider');
  }
  return context;
};

export const AppProvider = ({ children }) => {
  const [theme, setTheme] = useState('dark');
  const [settings, setSettings] = useState({
    voiceEnabled: true,
    autoSpeak: true,
    volume: 0.8
  });

  const value = {
    theme,
    setTheme,
    settings,
    setSettings
  };

  return (
    <AppContext.Provider value={value}>
      {children}
    </AppContext.Provider>
  );
};