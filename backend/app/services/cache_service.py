# ============================================================================
# app/services/cache_service.py - Redis Caching
# ============================================================================

"""
Cache service for storing and retrieving responses
"""

import json
import hashlib
from typing import Optional
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


class CacheService:
    """Simple in-memory cache (replace with Redis for production)"""
    
    def __init__(self):
        self._cache = {}
        self._stats = {"hits": 0, "misses": 0}
        logger.info("💾 Cache service initialized")
    
    async def get(self, key: str) -> Optional[dict]:
        """Get value from cache"""
        cache_key = self._hash_key(key)
        
        if cache_key in self._cache:
            self._stats["hits"] += 1
            logger.info("✨ Cache hit")
            return self._cache[cache_key]
        
        self._stats["misses"] += 1
        return None
    
    async def set(self, key: str, value: dict, ttl: int = 3600):
        """Set value in cache"""
        cache_key = self._hash_key(key)
        self._cache[cache_key] = value
        logger.info(f"💾 Cached response for key: {cache_key[:16]}...")
    
    async def clear(self):
        """Clear all cache"""
        self._cache.clear()
        logger.info("🗑️ Cache cleared")
    
    async def get_stats(self) -> dict:
        """Get cache statistics"""
        total = self._stats["hits"] + self._stats["misses"]
        hit_rate = self._stats["hits"] / total if total > 0 else 0
        
        return {
            "total_keys": len(self._cache),
            "hits": self._stats["hits"],
            "misses": self._stats["misses"],
            "hit_rate": round(hit_rate * 100, 2)
        }
    
    def _hash_key(self, key: str) -> str:
        """Generate hash for key"""
        return hashlib.md5(key.encode()).hexdigest()