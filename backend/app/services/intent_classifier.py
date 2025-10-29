"""
Intent Classification Service
Determines which agent should handle the user's request
"""

import logging
from typing import Dict, Optional
from app.core.config import settings, get_llm_config

logger = logging.getLogger(__name__)


class IntentClassifier:
    """Classifies user intent to route to appropriate agent"""
    
    def __init__(self):
        """Initialize the intent classifier with available LLM"""
        logger.info("🎯 Initializing Intent Classifier...")
        
        try:
            provider, api_key = get_llm_config()
            self.provider = provider
            
            if provider == "openai":
                from openai import AsyncOpenAI
                self.client = AsyncOpenAI(api_key=api_key)
                self.model = settings.DEFAULT_LLM_MODEL
            elif provider == "google":
                import google.generativeai as genai
                genai.configure(api_key=api_key)
                # Try gemini-1.5-flash first (more stable, faster)
                try:
                    self.client = genai.GenerativeModel('gemini-1.5-flash')
                    self.model = "gemini-1.5-flash"
                    # Test it works
                    _ = self.client.generate_content("test")
                except Exception:
                    # Fallback to pro if flash doesn't work
                    self.client = genai.GenerativeModel('gemini-1.5-pro')
                    self.model = "gemini-1.5-pro"
            elif provider == "groq":
                from groq import AsyncGroq
                self.client = AsyncGroq(api_key=api_key)
                self.model = "mixtral-8x7b-32768"
            else:
                raise ValueError(f"Unsupported LLM provider: {provider}")
                
            logger.info(f"✅ Intent Classifier initialized with {provider}")
            
        except Exception as e:
            logger.error(f"❌ Failed to initialize Intent Classifier: {e}")
            raise
    
    async def classify(self, text: str) -> Dict[str, any]:
        """
        Classify the intent of user input
        
        Args:
            text: User input text
            
        Returns:
            Dict containing agent_type, confidence, and reasoning
        """
        try:
            prompt = f"""Analyze this user request and determine which AI agent should handle it.

User Request: "{text}"

Available Agents:
1. research - For web searches, finding information, fact-checking
2. code - For programming, debugging, code generation, technical questions
3. analysis - For data analysis, spreadsheets, calculations, insights
4. creative - For writing, content creation, brainstorming, creative tasks
5. assistant - For general questions, scheduling, reminders, simple tasks
6. system - For app control, settings, technical issues with the system

Respond with ONLY the agent name (research/code/analysis/creative/assistant/system) and a brief one-sentence reason.
Format: agent_name|reason

Example: research|User wants to find current information about AI"""

            if self.provider == "openai":
                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.3,
                    max_tokens=100
                )
                result = response.choices[0].message.content.strip()
                
            elif self.provider == "google":
                try:
                    response = self.client.generate_content(prompt)
                    result = response.text.strip()
                except Exception as e:
                    logger.warning(f"Google API error in classification: {e}")
                    # Use rule-based fallback
                    return self.classify_simple(text)
                
            elif self.provider == "groq":
                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.3,
                    max_tokens=100
                )
                result = response.choices[0].message.content.strip()
            
            # Parse response
            parts = result.split('|')
            if len(parts) >= 2:
                agent_type = parts[0].strip().lower()
                reason = parts[1].strip()
            else:
                # Fallback parsing
                agent_type = result.strip().lower()
                reason = "Intent classification"
            
            # Validate agent type
            valid_agents = ['research', 'code', 'analysis', 'creative', 'assistant', 'system']
            if agent_type not in valid_agents:
                logger.warning(f"Invalid agent type '{agent_type}', defaulting to 'assistant'")
                agent_type = 'assistant'
                reason = "Default routing"
            
            logger.info(f"🎯 Intent: {agent_type} - {reason}")
            
            return {
                "agent_type": agent_type,
                "confidence": 0.8,  # Could be enhanced with actual confidence scoring
                "reasoning": reason
            }
            
        except Exception as e:
            logger.error(f"❌ Intent classification error: {e}")
            # Fallback to assistant for general queries
            return {
                "agent_type": "assistant",
                "confidence": 0.5,
                "reasoning": "Fallback due to classification error"
            }
    
    def classify_simple(self, text: str) -> str:
        """
        Simple rule-based classification (fallback method)
        
        Args:
            text: User input text
            
        Returns:
            Agent type as string
        """
        text_lower = text.lower()
        
        # Research keywords
        if any(word in text_lower for word in ['search', 'find', 'look up', 'what is', 'who is', 'when', 'where', 'research']):
            return 'research'
        
        # Code keywords
        if any(word in text_lower for word in ['code', 'program', 'debug', 'function', 'class', 'python', 'javascript', 'error']):
            return 'code'
        
        # Analysis keywords
        if any(word in text_lower for word in ['analyze', 'data', 'calculate', 'chart', 'graph', 'statistics', 'excel', 'csv']):
            return 'analysis'
        
        # Creative keywords
        if any(word in text_lower for word in ['write', 'create', 'story', 'poem', 'article', 'blog', 'creative', 'brainstorm']):
            return 'creative'
        
        # System keywords
        if any(word in text_lower for word in ['settings', 'config', 'system', 'app', 'restart', 'update']):
            return 'system'
        
        # Default to assistant
        return 'assistant'