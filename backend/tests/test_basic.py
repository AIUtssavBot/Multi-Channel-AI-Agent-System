"""
Create this file: tests/test_basic.py
"""

import pytest
import sys


def test_python_version():
    """Test Python version is 3.12+"""
    assert sys.version_info >= (3, 12), "Python 3.12+ required"


def test_imports():
    """Test that core packages can be imported"""
    try:
        import langchain
        import crewai
        import fastapi
        import pydantic
        assert True
    except ImportError as e:
        pytest.fail(f"Failed to import required package: {e}")


def test_environment_setup(test_env):
    """Test environment is properly configured"""
    assert os.environ.get("ENVIRONMENT") == "testing"
