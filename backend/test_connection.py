"""Quick test script to verify backend connection"""
import asyncio
import sys
import os

# Add the app directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

async def test_agents():
    """Test if agents can be created successfully"""
    try:
        from app.agents.research_agent import create_research_agent
        from app.agents.code_agent import create_code_agent
        from app.agents.analysis_agent import create_analysis_agent
        from app.agents.creative_agent import create_creative_agent
        from app.agents.assistant_agent import create_assistant_agent
        
        print("Testing agent creation...")
        
        # Test each agent
        agents = {
            "research": create_research_agent,
            "code": create_code_agent,
            "analysis": create_analysis_agent,
            "creative": create_creative_agent,
            "assistant": create_assistant_agent
        }
        
        for name, creator in agents.items():
            try:
                agent = creator()
                print(f"✅ {name} agent created successfully")
            except Exception as e:
                print(f"❌ {name} agent failed: {str(e)}")
                
    except Exception as e:
        print(f"❌ Error importing agents: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_agents())

