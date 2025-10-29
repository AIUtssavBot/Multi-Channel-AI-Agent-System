"""
Create this file: tests/conftest.py
"""

import pytest
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

@pytest.fixture(scope="session")
def test_env():
    """Setup test environment variables"""
    os.environ["ENVIRONMENT"] = "testing"
    os.environ["DATABASE_URL"] = "sqlite:///./test.db"
    os.environ["LOG_LEVEL"] = "DEBUG"
    yield
    # Cleanup after tests
    if os.path.exists("test.db"):
        os.remove("test.db")

@pytest.fixture
def mock_openai_key(monkeypatch):
    """Mock OpenAI API key"""
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-key-123")

@pytest.fixture
def sample_agent_config():
    """Sample agent configuration"""
    return {
        "role": "Test Agent",
        "goal": "Test goal",
        "backstory": "Test backstory"
    }
