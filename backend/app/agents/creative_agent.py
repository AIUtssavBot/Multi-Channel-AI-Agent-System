# ============================================================================
# app/agents/creative_agent.py - Creative Writer Agent
# ============================================================================

"""
Creative content generation agent
"""

from crewai import Agent
from app.core.config import settings, get_llm_config


def create_creative_agent() -> Agent:
    """Create creative writing agent"""
    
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
                temperature=0.7,
                api_key=api_key,
            )
        elif provider == "anthropic":
            try:
                from langchain_anthropic import ChatAnthropic
                llm = ChatAnthropic(
                    model="claude-3-5-sonnet-20241022",
                    temperature=0.7,
                api_key=api_key,
                )
            except ImportError:
                from langchain_openai import ChatOpenAI
                llm = ChatOpenAI(
                    model="gpt-3.5-turbo",
                    temperature=0.7,
                    api_key=api_key,
                )
        else:
            # Default to Google via litellm
            llm = "gemini/gemini-1.5-pro"
    except ValueError as e:
        raise ValueError(f"No LLM API key configured. Please set one in .env file. Error: {e}")
    
    agent = Agent(
        role='Creative Writer',
        goal='Create engaging, original content tailored to the audience',
        backstory="""You are a creative writer and content strategist with expertise in 
        various writing styles including blog posts, articles, stories, marketing copy, and 
        social media content. You adapt your tone and style to match the requirements and 
        create compelling, original content that resonates with the target audience.""",
        tools=[],
        llm=llm,
        allow_delegation=False,
        max_iter=settings.MAX_AGENT_ITERATIONS
    )
    
    return agent
