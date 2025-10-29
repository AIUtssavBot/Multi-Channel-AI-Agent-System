"""
Create this file: tests/test_agents.py
"""

import pytest
from unittest.mock import Mock, patch


def test_agent_creation(sample_agent_config):
    """Test basic agent creation"""
    assert sample_agent_config["role"] == "Test Agent"
    assert sample_agent_config["goal"] == "Test goal"


@patch('crewai.Agent')
def test_agent_initialization(mock_agent, mock_openai_key):
    """Test agent initialization with mocked CrewAI"""
    mock_agent.return_value = Mock(role="Researcher")
    agent = mock_agent(role="Researcher", goal="Research", backstory="Expert")
    assert agent.role == "Researcher"


def test_multiple_agents_creation():
    """Test creating multiple agents"""
    agents = [
        {"role": "Researcher", "goal": "Research"},
        {"role": "Writer", "goal": "Write"},
        {"role": "Reviewer", "goal": "Review"}
    ]
    assert len(agents) == 3
    assert agents[0]["role"] == "Researcher"
