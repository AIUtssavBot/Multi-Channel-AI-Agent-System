"""
app/agents/research_agent.py - Research Specialist Agent
"""

from crewai import Agent
from app.tools.web_search import web_search_tool
from app.core.config import settings, get_llm_config


def create_research_agent() -> Agent:
    """Create research specialist agent"""
    from app.utils.logger import setup_logger
    logger = setup_logger(__name__)
    
    # Get the first available LLMасн configuration
    try:
        provider, api_key = get_llm_config()
        logger.info(f"Using LLM provider: {provider}")
        
        # Initialize based on provider
        # Use model string identifiers that CrewAI/litellm can handle
        if provider == "google":
            logger.info("Using Google Gemini via litellm (model string)")
            # Use gemini-1.5-pro or gemini-pro model identifier for litellm
            llm = "gemini/gemini-2.5-flash"
        elif provider == "openai":
            from langchain_openai import ChatOpenAI
            llm = ChatOpenAI(
                model="gpt-4o",
                temperature=0.3,
                api_key=api_key,
            )
        elif provider == "anthropic":
            try:
                from langchain_anthropic import ChatAnthropic
                llm = ChatAnthropic(
                    model="claude-3-5-sonnet-20241022",
                    temperature=0.3,
                    api_key=api_key,
                )
            except ImportError:
                # Fallback if langchain_anthropic not installed
                from langchain_openai import ChatOpenAI
                llm = ChatOpenAI(
                    model="gpt-3.5-turbo",
                    temperature=0.3,
                    api_key=api_key,
                )
        else:
            # Default to Google
            logger.info("Defaulting to Google Gemini via litellm")
            llm = "gemini/gemini-1.5-pro"
    except ValueError as e:
        raise ValueError(f"No LLM API key configured. Please set one in .env file. Error: {e}")
    
    if not llm:
        raise ValueError("LLM not properly initialized")
    
    agent = Agent(
        role='Research Specialist',
        goal='Find accurate, up-to-date information quickly and provide well-sourced answers',
        backstory="""You are an expert research specialist with years of experience in 
        information gathering, fact-checking, and synthesis. You excel at finding reliable 
        sources and providing comprehensive, accurate information. You always cite your sources 
        and verify information from multiple places when possible.""",
        tools=[],  # No tools for now to avoid tool format issues
        llm=llm,
        allow_delegation=False,
        max_iter=settings.MAX_AGENT_ITERATIONS
    )
    
    return agent