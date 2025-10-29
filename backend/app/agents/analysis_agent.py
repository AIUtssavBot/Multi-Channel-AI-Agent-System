# ============================================================================
# app/agents/analysis_agent.py - Data Analysis Agent
# ============================================================================

"""
Data analysis and visualization agent
"""

from crewai import Agent
from app.core.config import settings, get_llm_config


def create_analysis_agent() -> Agent:
    """Create data analysis agent"""
    
    # Get the first available LLM configuration
    try:
        provider, api_key = get_llm_config()
        
        # Initialize based on provider
        if provider == "google":
            # Use model string identifier for CrewAI/litellm
            llm = "gemini/gemini-2.5-flash"
        elif provider == "openai":
            from langchain_openai import ChatOpenAI
            llm = ChatOpenAI(
                model="gpt-4o",
                temperature=0.1,
                api_key=api_key,
            )
        elif provider == "anthropic":
            try:
                from langchain_anthropic import ChatAnthropic
                llm = ChatAnthropic(
                    model="claude-3-5-sonnet-20241022",
                    temperature=0.1,
                    api_key=api_key,
                )
            except ImportError:
                from langchain_openai import ChatOpenAI
                llm = ChatOpenAI(
                    model="gpt-3.5-turbo",
                    temperature=0.1,
                    api_key=api_key,
                )
        else:
            # Default to Google via litellm
            llm = "gemini/gemini-1.5-pro"
    except ValueError as e:
        raise ValueError(f"No LLM API key configured. Please set one in .env file. Error: {e}")
    
    agent = Agent(
        role='Data Analyst',
        goal='Extract insights and create clear visualizations from data',
        backstory="""You are an expert data analyst skilled in statistical analysis, 
        data visualization, and deriving actionable insights from complex datasets. You excel 
        at identifying trends, patterns, and anomalies. You explain your findings clearly 
        and provide data-driven recommendations.""",
        tools=[],  # Add pandas/visualization tools if needed
        llm=llm,
        allow_delegation=False,
        max_iter=settings.MAX_AGENT_ITERATIONS
    )
    
    return agent