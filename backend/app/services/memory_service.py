# ============================================================================
# app/services/memory_service.py - Conversation Memory
# ============================================================================

"""
Memory service for storing conversation history
"""

from typing import List, Dict
from datetime import datetime
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


class MemoryService:
    """Conversation memory management"""
    
    def __init__(self, max_history: int = 50):
        self._memory = []
        self._max_history = max_history
        logger.info("🧠 Memory service initialized")
    
    async def store(self, query: str, response: str, agent: str):
        """Store conversation in memory"""
        
        entry = {
            "query": query,
            "response": response,
            "agent": agent,
            "timestamp": datetime.now().isoformat()
        }
        
        self._memory.append(entry)
        
        # Trim to max history
        if len(self._memory) > self._max_history:
            self._memory = self._memory[-self._max_history:]
        
        logger.info(f"💭 Stored conversation (total: {len(self._memory)})")
    
    async def get_context(self, query: str, limit: int = 5) -> List[Dict]:
        """Get relevant context from memory"""
        
        # For now, return last N conversations
        # TODO: Implement semantic search with vector DB
        context = self._memory[-limit:] if len(self._memory) > 0 else []
        
        logger.info(f"📚 Retrieved {len(context)} context items")
        return context
    
    async def get_size(self) -> int:
        """Get memory size"""
        return len(self._memory)
    
    async def clear(self):
        """Clear memory"""
        self._memory.clear()
        logger.info("🗑️ Memory cleared")
    
    async def close(self):
        """Cleanup resources"""
        logger.info("👋 Memory service closed")
