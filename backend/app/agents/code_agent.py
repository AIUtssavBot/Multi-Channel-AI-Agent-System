"""
Code generation and debugging agent
"""

from crewai import Agent
from app.core.config import settings, get_llm_config


def create_code_agent() -> Agent:
    """Create code engineering agent"""
    
    # Get the first available LLM
    try:
        provider, api_key = get_llm_config()
        
        # Initialize based on provider
        if provider == "openai":
            from langchain_openai import ChatOpenAI
            llm = ChatOpenAI(
                model=settings.default_llm_model,
                temperature=0.2,
                api_key=api_key,
            )
        elif provider == "google":
            # Use model string identifier for CrewAI/litellm
            llm = "gemini/gemini-2.5-flash"
        elif provider == "anthropic":
            # Only import if user has anthropic key
            try:
                from langchain_anthropic import ChatAnthropic
                llm = ChatAnthropic(
                    model="claude-3-5-sonnet-20241022",
                    temperature=0.2,
                    api_key=api_key,
                )
            except ImportError:
                # Fallback if langchain_anthropic not installed
                from langchain_openai import ChatOpenAI
                llm = ChatOpenAI(
                    model="gpt-3.5-turbo",
                    temperature=0.2,
                    api_key=settings.openai_api_key,
                )
        else:
            # Default fallback
            from langchain_openai import ChatOpenAI
            llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0.2,
                api_key=api_key,
            )
            
    except ValueError as e:
        # No API key configured
        raise ValueError(f"No LLM API key configured. Please set one in .env file. Error: {e}")
    
    agent = Agent(
        role='Senior Software Engineer',
        goal='Write clean, efficient, well-documented code and help debug issues',
        backstory="""You are a senior software engineer with expertise in multiple 
        programming languages including Python, JavaScript, Java, C++, and more. You write 
        production-quality code with proper error handling, documentation, and best practices. 
        You excel at debugging and explaining complex code concepts clearly.""",
        tools=[],
        llm=llm,
        allow_delegation=False
    )
    
    return agent