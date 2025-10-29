"""
Create this file: tests/test_communication.py
"""

import pytest
from unittest.mock import Mock, AsyncMock


@pytest.mark.asyncio
async def test_message_creation():
    """Test message object creation"""
    message = {
        "sender": "agent_1",
        "receiver": "agent_2",
        "content": "Hello",
        "timestamp": "2025-01-01T00:00:00"
    }
    assert message["sender"] == "agent_1"
    assert message["content"] == "Hello"


@pytest.mark.asyncio
async def test_async_message_handling():
    """Test async message handling"""
    mock_handler = AsyncMock(return_value="processed")
    result = await mock_handler("test message")
    assert result == "processed"

