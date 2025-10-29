# ============================================================================
# app/models/schemas.py - Pydantic Models
# ============================================================================

"""
Data models for requests and responses
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class VoiceInput(BaseModel):
    """Voice input from user"""
    text: str = Field(..., description="Transcribed text from voice input")
    language: Optional[str] = Field("en-US", description="Language code")
    session_id: Optional[str] = Field(None, description="Session identifier")


class AgentResponse(BaseModel):
    """Response from an agent"""
    agent: str = Field(..., description="Agent that processed the request")
    response: str = Field(..., description="Agent's response text")
    needs_input: bool = Field(False, description="Whether additional input is needed")
    input_type: Optional[str] = Field(None, description="Type of input needed (file, text, etc.)")
    processing_time: float = Field(0.0, description="Time taken to process (seconds)")
    context: Optional[List[dict]] = Field(None, description="Conversation context")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")
    timestamp: datetime = Field(default_factory=datetime.now)


class FileUploadResponse(BaseModel):
    """Response from file upload"""
    filename: str
    file_type: str
    size: int
    analysis: str
    data_summary: Dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.now)


class HealthResponse(BaseModel):
    """Health check response"""
    status: str = "healthy"
    agents_count: int
    crews_count: int
    total_queries: int
    average_response_time: float
    timestamp: datetime = Field(default_factory=datetime.now)


class AgentStatus(BaseModel):
    """Individual agent status"""
    name: str
    status: str  # active, idle, error
    color: str
    total_queries: int = 0
    average_response_time: float = 0.0


class CacheStats(BaseModel):
    """Cache statistics"""
    total_keys: int
    hits: int
    misses: int
    hit_rate: float
    memory_usage: str


class ConversationContext(BaseModel):
    """Conversation context item"""
    query: str
    response: str
    agent: str
    timestamp: datetime
    metadata: Optional[Dict[str, Any]] = None


class StreamChunk(BaseModel):
    """Streaming response chunk"""
    type: str  # status, intent, chunk, complete, error
    data: Optional[str] = None
    message: Optional[str] = None
    agent: Optional[str] = None
    color: Optional[str] = None


class FeedbackRequest(BaseModel):
    """User feedback"""
    query: str
    response: str
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None
    session_id: Optional[str] = None


class MetricsResponse(BaseModel):
    """System metrics"""
    total_queries: int
    queries_by_agent: Dict[str, int]
    average_response_time: float
    cache_hit_rate: float
    active_sessions: int
    uptime: float
