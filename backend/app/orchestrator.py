"""
JARVIS AI System - Master Orchestrator
Manages all AI agents and routes queries appropriately
"""

import asyncio
from typing import AsyncIterator, Dict, List, Optional
from datetime import datetime

from crewai import Crew, Process
from app.agents.research_agent import create_research_agent
from app.agents.code_agent import create_code_agent
from app.agents.analysis_agent import create_analysis_agent
from app.agents.creative_agent import create_creative_agent
from app.agents.assistant_agent import create_assistant_agent
from app.services.intent_classifier import IntentClassifier
from app.services.memory_service import MemoryService
from app.models.schemas import AgentResponse, FileUploadResponse, HealthResponse
from app.utils.logger import setup_logger
from app.services.file_processor import FileProcessor

logger = setup_logger(__name__)


class MasterOrchestrator:
    """
    Master orchestrator that manages all AI agents and coordinates their work.
    This is the brain of the JARVIS system.
    """
    
    def __init__(self, cache_service):
        self.cache_service = cache_service
        self.intent_classifier = IntentClassifier()
        self.memory_service = MemoryService()
        self.file_processor = FileProcessor()
        
        # Agent storage
        self.agents = {}
        self.crews = {}
        
        # Metrics
        self.metrics = {
            "total_queries": 0,
            "queries_by_agent": {},
            "average_response_time": 0,
            "cache_hits": 0
        }
        
        logger.info("🧠 Master Orchestrator initialized")
    
    async def initialize(self):
        """Initialize all agents and crews"""
        logger.info("🔧 Initializing agents...")
        
        try:
            # Set environment variables for litellm if using Google
            from app.core.config import settings
            import os
            if settings.google_api_key and not os.getenv("GEMINI_API_KEY"):
                os.environ["GEMINI_API_KEY"] = settings.google_api_key
                os.environ["GOOGLE_API_KEY"] = settings.google_api_key  # Also set for compatibility
            
            # Create individual agents
            self.agents = {
                "research": create_research_agent(),
                "code": create_code_agent(),
                "analysis": create_analysis_agent(),
                "creative": create_creative_agent(),
                "assistant": create_assistant_agent()
            }
            
            # Create crews for complex multi-agent tasks
            self._create_crews()
            
            logger.info(f"✅ {len(self.agents)} agents initialized successfully")
            
        except Exception as e:
            logger.error(f"❌ Failed to initialize agents: {str(e)}")
            raise
    
    def _create_crews(self):
        """Create agent crews for collaborative tasks"""
        
        # Research + Analysis Crew
        self.crews["research_analysis"] = Crew(
            agents=[self.agents["research"], self.agents["analysis"]],
            process=Process.sequential,
            verbose=False
        )
        
        # Research + Code Crew
        self.crews["research_code"] = Crew(
            agents=[self.agents["research"], self.agents["code"]],
            process=Process.sequential,
            verbose=False
        )
        
        logger.info(f"✅ {len(self.crews)} crews created")
    
    async def process(self, user_input: str) -> AgentResponse:
        """
        Main processing pipeline for user queries
        
        Args:
            user_input: The user's voice/text input
            
        Returns:
            AgentResponse with the agent's reply
        """
        start_time = datetime.now()
        
        try:
            # Step 1: Classify intent (0.2-0.4s)
            intent_result = await self.intent_classifier.classify(user_input)
            intent = intent_result.get("agent_type", "assistant") if isinstance(intent_result, dict) else intent_result
            logger.info(f"🎯 Intent: {intent}")
            
            # Step 2: Get conversation context
            context = await self.memory_service.get_context(user_input)
            
            # Step 3: Check if file input is needed
            if self._requires_file_input(user_input, intent):
                return self._request_file_upload(intent)
            
            # Step 4: Route to appropriate agent(s)
            result = await self._execute_agent(intent, user_input, context)
            
            # Step 5: Store in memory
            await self.memory_service.store(user_input, result, intent)
            
            # Calculate processing time
            processing_time = (datetime.now() - start_time).total_seconds()
            
            # Update metrics
            self._update_metrics(intent, processing_time)
            
            return AgentResponse(
                agent=intent,
                response=result,
                needs_input=False,
                processing_time=processing_time,
                context=context
            )
            
        except Exception as e:
            logger.error(f"❌ Processing error: {str(e)}")
            return AgentResponse(
                agent="error",
                response=f"I encountered an error: {str(e)}. Please try again.",
                needs_input=False,
                processing_time=0
            )
    
    async def process_stream(self, user_input: str) -> AsyncIterator[dict]:
        """
        Stream agent response in real-time for better UX
        
        Args:
            user_input: The user's input
            
        Yields:
            Dict chunks with type and data
        """
        try:
            # Send immediate feedback
            yield {"type": "status", "message": "Analyzing your query..."}
            await asyncio.sleep(0.1)
            
            # Classify intent
            intent_result = await self.intent_classifier.classify(user_input)
            intent = intent_result.get("agent_type", "assistant") if isinstance(intent_result, dict) else intent_result
            yield {"type": "intent", "agent": intent, "color": self._get_agent_color(intent)}
            
            # Get context
            context = await self.memory_service.get_context(user_input)
            
            # Check file requirement
            if self._requires_file_input(user_input, intent):
                yield {
                    "type": "needs_input",
                    "input_type": "file",
                    "message": "I'll need a file to analyze that data."
                }
                return
            
            # Processing status
            yield {"type": "status", "message": "Processing with agent..."}
            
            # Execute agent and stream response
            async for chunk in self._stream_agent_response(intent, user_input, context):
                yield {"type": "chunk", "data": chunk}
                await asyncio.sleep(0.05)  # Control streaming speed
            
            # Store in memory
            full_response = "".join([c["data"] for c in self._stream_agent_response(intent, user_input, context)])
            await self.memory_service.store(user_input, full_response, intent)
            
            yield {"type": "complete", "agent": intent}
            
        except Exception as e:
            logger.error(f"❌ Streaming error: {str(e)}")
            yield {"type": "error", "message": str(e)}
    
    async def _execute_agent(self, intent: str, query: str, context: List[dict]) -> str:
        """Execute the appropriate agent based on intent"""
        
        agent = self.agents.get(intent)
        
        if not agent:
            return "I can help with research, coding, analysis, creative writing, or personal assistance. What would you like?"
        
        # Format query with context
        full_query = self._format_query_with_context(query, context)
        
        # Execute agent using CrewAI Crew with a Task
        try:
            from crewai import Task, Crew, Process
            task = Task(
                description=full_query,
                agent=agent,
                expected_output="A helpful and appropriate response to the user's query"
            )
            # Create a simple crew with one agent and one task
            crew = Crew(
                agents=[agent],
                tasks=[task],
                process=Process.sequential,
                verbose=False
            )
            result = await asyncio.to_thread(crew.kickoff)
            # Extract text from result
            if hasattr(result, 'raw'):
                return result.raw
            elif hasattr(result, 'output'):
                return str(result.output)
            elif isinstance(result, str):
                return result
            else:
                return str(result)
        except Exception as e:
            logger.error(f"❌ Agent execution error: {str(e)}")
            import traceback
            logger.error(f"Traceback: {traceback.format_exc()}")
            return f"I encountered an issue: {str(e)}. Let me try a different approach."
    
    async def _stream_agent_response(self, intent: str, query: str, context: List[dict]) -> AsyncIterator[dict]:
        """Stream agent response word by word"""
        
        # Get full response
        response = await self._execute_agent(intent, query, context)
        
        # Stream word by word
        words = response.split()
        for i, word in enumerate(words):
            yield {"data": word + " " if i < len(words) - 1 else word}
            await asyncio.sleep(0)
    
    async def process_file(self, file) -> FileUploadResponse:
        """
        Process uploaded file through analysis agent
        
        Args:
            file: UploadFile object
            
        Returns:
            FileUploadResponse with analysis
        """
        try:
            logger.info(f"📁 Processing file: {file.filename}")
            
            # Process file
            file_data = await self.file_processor.process(file)
            
            # Analyze with analysis agent
            analysis_agent = self.agents["analysis"]
            analysis_prompt = f"""Analyze this data and provide insights:
            
File: {file.filename}
Data summary: {file_data['summary']}
Rows: {file_data.get('rows', 'N/A')}
Columns: {file_data.get('columns', 'N/A')}

Provide:
1. Key insights
2. Trends or patterns
3. Recommendations
"""
            
            result = await asyncio.to_thread(analysis_agent.execute_task, analysis_prompt)
            
            return FileUploadResponse(
                filename=file.filename,
                file_type=file.content_type,
                size=file.size,
                analysis=result,
                data_summary=file_data
            )
            
        except Exception as e:
            logger.error(f"❌ File processing error: {str(e)}")
            raise
    
    def _requires_file_input(self, text: str, intent: str) -> bool:
        """Check if query requires file upload"""
        
        if intent != "analysis":
            return False
        
        file_keywords = [
            "analyze", "process", "visualize", "data", "spreadsheet",
            "csv", "excel", "file", "document", "this data"
        ]
        
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in file_keywords)
    
    def _request_file_upload(self, intent: str) -> AgentResponse:
        """Request file upload from user"""
        
        messages = {
            "analysis": "I'll need your data file to analyze. Please upload a CSV or Excel file.",
            "code": "I'll need the file you want me to work with. Please upload it.",
            "creative": "I'll need the document to review. Please upload it."
        }
        
        return AgentResponse(
            agent=intent,
            response=messages.get(intent, "I'll need a file to help with that. Please upload it."),
            needs_input=True,
            input_type="file",
            processing_time=0.1
        )
    
    def _format_query_with_context(self, query: str, context: List[dict]) -> str:
        """Format query with conversation context"""
        
        if not context:
            return query
        
        context_str = "\n".join([
            f"Previous: {item['query']}\nResponse: {item['response'][:100]}..."
            for item in context[-3:]  # Last 3 interactions
        ])
        
        return f"""Context from previous conversation:
{context_str}

Current query: {query}

Please respond considering the context above."""
    
    def _get_agent_color(self, intent: str) -> str:
        """Get color code for agent"""
        colors = {
            "research": "#3B82F6",
            "code": "#10B981",
            "analysis": "#F59E0B",
            "creative": "#8B5CF6",
            "assistant": "#EC4899",
            "system": "#6B7280"
        }
        return colors.get(intent, "#6B7280")
    
    def _update_metrics(self, intent: str, processing_time: float):
        """Update system metrics"""
        self.metrics["total_queries"] += 1
        self.metrics["queries_by_agent"][intent] = self.metrics["queries_by_agent"].get(intent, 0) + 1
        
        # Update average response time
        total = self.metrics["total_queries"]
        avg = self.metrics["average_response_time"]
        self.metrics["average_response_time"] = ((avg * (total - 1)) + processing_time) / total
    
    async def get_agents_status(self) -> Dict[str, str]:
        """Get status of all agents"""
        return {
            agent_name: "active" for agent_name in self.agents.keys()
        }
    
    async def health_check(self) -> HealthResponse:
        """System health check"""
        return HealthResponse(
            status="healthy",
            agents_count=len(self.agents),
            crews_count=len(self.crews),
            total_queries=self.metrics["total_queries"],
            average_response_time=self.metrics["average_response_time"]
        )
    
    async def get_metrics(self) -> dict:
        """Get detailed system metrics"""
        return {
            "metrics": self.metrics,
            "cache_stats": await self.cache_service.get_stats(),
            "memory_size": await self.memory_service.get_size()
        }
    
    async def cleanup(self):
        """Cleanup resources"""
        logger.info("🧹 Cleaning up orchestrator...")
        await self.memory_service.close()
        logger.info("✅ Cleanup complete")