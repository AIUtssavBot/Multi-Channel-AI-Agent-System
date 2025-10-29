// src/components/Voice/VoiceInput.jsx - Complete Voice Input Component

import React, { useState, useEffect, useRef } from 'react';
import { Mic, MicOff, Loader } from 'lucide-react';
import { processVoice } from '../../services/api';
import './VoiceInput.css';

const VoiceInput = ({ onMessage, onAgentChange, onUploadNeeded, onListeningChange }) => {
  const [isListening, setIsListening] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const recognitionRef = useRef(null);

  useEffect(() => {
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
      const SpeechRecognition = window.webkitSpeechRecognition || window.SpeechRecognition;
      const recognition = new SpeechRecognition();
      
      recognition.continuous = true;
      recognition.interimResults = true;
      recognition.lang = 'en-US';

      recognition.onresult = (event) => {
        let finalTranscript = '';
        for (let i = event.resultIndex; i < event.results.length; i++) {
          if (event.results[i].isFinal) {
            finalTranscript += event.results[i][0].transcript;
          }
        }
        if (finalTranscript) {
          handleVoiceCommand(finalTranscript);
        }
      };

      recognition.onerror = (event) => {
        console.error('Speech error:', event.error);
        setIsListening(false);
        onListeningChange(false);
      };

      recognitionRef.current = recognition;
    }

    return () => recognitionRef.current?.stop();
  }, []);

  const toggleListening = () => {
    if (isListening) {
      recognitionRef.current?.stop();
      setIsListening(false);
      onListeningChange(false);
    } else {
      recognitionRef.current?.start();
      setIsListening(true);
      onListeningChange(true);
    }
  };

  const handleVoiceCommand = async (text) => {
    setIsProcessing(true);
    onMessage({ type: 'user', text, timestamp: new Date() });

    try {
      const response = await processVoice(text);
      onAgentChange(response.agent);
      
      if (response.needs_input && response.input_type === 'file') {
        onUploadNeeded();
      }
      
      onMessage({
        type: 'assistant',
        text: response.response,
        agent: response.agent,
        timestamp: new Date()
      });

      // Speak response
      if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(response.response);
        utterance.rate = 1.1;
        utterance.pitch = 1.0;
        speechSynthesis.speak(utterance);
      }
    } catch (error) {
      console.error('Error:', error);
      onMessage({
        type: 'error',
        text: 'Sorry, I encountered an error. Please try again.',
        timestamp: new Date()
      });
    } finally {
      setIsProcessing(false);
    }
  };

  return (
    <div className="voice-input-wrapper">
      <button
        onClick={toggleListening}
        className={`mic-button ${isListening ? 'listening' : ''} ${isProcessing ? 'processing' : ''}`}
        disabled={isProcessing}
      >
        {isProcessing ? (
          <Loader size={32} className="spinner" />
        ) : isListening ? (
          <Mic size={32} />
        ) : (
          <MicOff size={32} />
        )}
      </button>
      
      {isListening && (
        <div className="listening-indicator">
          <div className="pulse-ring"></div>
          <div className="pulse-ring delay-1"></div>
          <div className="pulse-ring delay-2"></div>
          <p>Listening...</p>
        </div>
      )}
      
      {transcript && (
        <div className="transcript-preview">
          <p>{transcript}</p>
        </div>
      )}
    </div>
  );
};

export default VoiceInput;