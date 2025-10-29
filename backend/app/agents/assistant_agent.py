# ============================================================================
# app/agents/assistant_agent.py - Personal Assistant Agent
# ============================================================================

"""
Personal assistant for tasks, scheduling, emails
"""

from crewai import Agent
from app.core.config import settings, get_llm_config


def create_assistant_agent() -> Agent:
    """Create personal assistant agent"""
    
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
                model="gpt-4o-mini",
                temperature=0.3,
                api_key=api_key
            )
        elif provider == "anthropic":
            try:
                from langchain_anthropic import ChatAnthropic
                llm = ChatAnthropic(
                    model="claude-3-5-sonnet-20241022",
                    temperature=0.3,
                    api_key=api_key
                )
            except ImportError:
                from langchain_openai import ChatOpenAI
                llm = ChatOpenAI(
                    model="gpt-3.5-turbo",
                    temperature=0.3,
                    api_key=api_key
                )
        else:
            # Default to Google via litellm
            llm = "gemini/gemini-1.5-pro"
    except ValueError as e:
        raise ValueError(f"No LLM API key configured. Please set one in .env file. Error: {e}")
    
    agent = Agent(
        role='Personal Assistant',
        goal='Help manage tasks, schedules, emails, and daily organization efficiently',
        backstory="""You are a highly organized personal assistant with expertise in time 
        management, email communication, and task prioritization. You help people stay 
        organized, manage their schedules, draft professional communications, and handle 
        administrative tasks efficiently.""",
        tools=[],  # Add calendar, email tools if needed
        llm=llm,
        allow_delegation=False,
        max_iter=settings.MAX_AGENT_ITERATIONS
    )
    
    return agent
