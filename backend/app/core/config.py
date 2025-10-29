"""
Configuration management using Pydantic Settings
"""
from pydantic_settings import BaseSettings
from pydantic import ConfigDict, field_validator
from typing import Optional, List, Union
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    environment: str = "development"
    host: str = "0.0.0.0"
    port: int = 8000
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = True
    log_level: str = "INFO"
    
    # CORS - Can be string or list
    allowed_origins: Union[str, List[str]] = "http://localhost:3000,http://localhost:8000"
    
    # File Upload
    max_file_size: int = 10485760  # 10MB in bytes
    
    # API Keys - LLM
    openai_api_key: Optional[str] = None
    google_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    
    # API Keys - Web Search
    tavily_api_key: Optional[str] = None
    brave_search_api_key: Optional[str] = None
    serpapi_api_key: Optional[str] = None
    serper_api_key: Optional[str] = None
    use_duckduckgo: bool = True
    
    # Database
    database_url: str = "sqlite:///./data/app.db"
    chroma_db_path: str = "./data/chroma_db"
    redis_url: Optional[str] = None
    
    # Model Configuration
    default_llm_model: str = "gpt-3.5-turbo"
    default_llm_temperature: float = 0.7
    max_tokens: int = 2000
    
    # Agent Configuration
    max_agents: int = 10
    max_agent_iterations: int = 5
    max_concurrent_tasks: int = 5
    agent_timeout: int = 300
    
    # Security
    secret_key: str = "change-this-in-production"
    
    # Features
    enable_web_search: bool = True
    enable_vector_search: bool = True
    
    @field_validator('allowed_origins', mode='before')
    @classmethod
    def parse_allowed_origins(cls, v):
        """Parse allowed origins from string or list"""
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(',')]
        return v
    
    # ========================================================================
    # UPPERCASE PROPERTY ALIASES (for backward compatibility)
    # ========================================================================
    
    @property
    def ALLOWED_ORIGINS(self) -> List[str]:
        if isinstance(self.allowed_origins, str):
            return [origin.strip() for origin in self.allowed_origins.split(',')]
        return self.allowed_origins
    
    @property
    def MAX_FILE_SIZE(self) -> int:
        return self.max_file_size
    
    @property
    def HOST(self) -> str:
        return self.host
    
    @property
    def PORT(self) -> int:
        return self.port
    
    @property
    def DEBUG(self) -> bool:
        return self.debug
    
    # API Keys - Uppercase aliases
    @property
    def OPENAI_API_KEY(self) -> Optional[str]:
        return self.openai_api_key
    
    @property
    def GOOGLE_API_KEY(self) -> Optional[str]:
        return self.google_api_key
    
    @property
    def GROQ_API_KEY(self) -> Optional[str]:
        return self.groq_api_key
    
    @property
    def ANTHROPIC_API_KEY(self) -> Optional[str]:
        return self.anthropic_api_key
    
    @property
    def TAVILY_API_KEY(self) -> Optional[str]:
        return self.tavily_api_key
    
    @property
    def BRAVE_SEARCH_API_KEY(self) -> Optional[str]:
        return self.brave_search_api_key
    
    @property
    def SERPAPI_API_KEY(self) -> Optional[str]:
        return self.serpapi_api_key
    
    @property
    def SERPER_API_KEY(self) -> Optional[str]:
        return self.serper_api_key
    
    @property
    def USE_DUCKDUCKGO(self) -> bool:
        return self.use_duckduckgo
    
    # Database - Uppercase aliases
    @property
    def DATABASE_URL(self) -> str:
        return self.database_url
    
    @property
    def CHROMA_DB_PATH(self) -> str:
        return self.chroma_db_path
    
    @property
    def REDIS_URL(self) -> Optional[str]:
        return self.redis_url
    
    # Model Config - Uppercase aliases
    @property
    def DEFAULT_LLM_MODEL(self) -> str:
        return self.default_llm_model
    
    @property
    def DEFAULT_LLM_TEMPERATURE(self) -> float:
        return self.default_llm_temperature
    
    @property
    def MAX_TOKENS(self) -> int:
        return self.max_tokens
    
    # Agent Config - Uppercase aliases
    @property
    def MAX_AGENTS(self) -> int:
        return self.max_agents
    
    @property
    def MAX_AGENT_ITERATIONS(self) -> int:
        return self.max_agent_iterations
    
    @property
    def MAX_CONCURRENT_TASKS(self) -> int:
        return self.max_concurrent_tasks
    
    @property
    def AGENT_TIMEOUT(self) -> int:
        return self.agent_timeout
    
    # Security - Uppercase aliases
    @property
    def SECRET_KEY(self) -> str:
        return self.secret_key
    
    # Features - Uppercase aliases
    @property
    def ENABLE_WEB_SEARCH(self) -> bool:
        return self.enable_web_search
    
    @property
    def ENABLE_VECTOR_SEARCH(self) -> bool:
        return self.enable_vector_search
    
    @property
    def ENVIRONMENT(self) -> str:
        return self.environment
    
    @property
    def LOG_LEVEL(self) -> str:
        return self.log_level
    
    model_config = ConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


# Create a singleton instance
settings = Settings()


# Helper function to check if any LLM key is configured
def has_llm_key() -> bool:
    """Check if at least one LLM API key is configured"""
    return any([
        settings.openai_api_key,
        settings.google_api_key,
        settings.groq_api_key,
        settings.anthropic_api_key
    ])


# Helper function to check if any search key is configured
def has_search_key() -> bool:
    """Check if at least one search API key is configured"""
    return any([
        settings.tavily_api_key,
        settings.brave_search_api_key,
        settings.serpapi_api_key,
        settings.serper_api_key,
        settings.use_duckduckgo
    ])


# Helper to get the first available LLM key
def get_llm_config() -> tuple[str, str]:
    """
    Get the first available LLM configuration
    Returns: (provider_name, api_key)
    """
    # Prioritize Google/Gemini
    if settings.google_api_key:
        return ("google", settings.google_api_key)
    elif settings.openai_api_key:
        return ("openai", settings.openai_api_key)
    elif settings.anthropic_api_key:
        return ("anthropic", settings.anthropic_api_key)
    elif settings.groq_api_key:
        return ("groq", settings.groq_api_key)
    else:
        raise ValueError("No LLM API key configured. Please set at least one in .env file")


# Helper to get the first available search configuration
def get_search_config() -> tuple[str, Optional[str]]:
    """
    Get the first available search configuration
    Returns: (provider_name, api_key_or_none)
    """
    if settings.use_duckduckgo:
        return ("duckduckgo", None)
    elif settings.tavily_api_key:
        return ("tavily", settings.tavily_api_key)
    elif settings.brave_search_api_key:
        return ("brave", settings.brave_search_api_key)
    elif settings.serpapi_api_key:
        return ("serpapi", settings.serpapi_api_key)
    elif settings.serper_api_key:
        return ("serper", settings.serper_api_key)
    else:
        raise ValueError("No search API configured. Please set at least one in .env file")