"""
Web Search Tool for AI Agents
Supports multiple search providers: DuckDuckGo, Tavily, Brave, etc.
"""
from typing import Optional, Type, Any
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from langchain_core.callbacks import CallbackManagerForToolRun
import logging

from app.core.config import settings

logger = logging.getLogger(__name__)


class WebSearchInput(BaseModel):
    """Input schema for web search"""
    query: str = Field(description="The search query to look up")
    max_results: int = Field(default=5, description="Maximum number of results to return")


class WebSearchTool(BaseTool):
    """Tool for searching the web"""
    
    name: str = "web_search"
    description: str = "Search the web for information. Use this when you need current information or facts."
    args_schema: Type[BaseModel] = WebSearchInput
    
    def _run(
        self,
        query: str,
        max_results: int = 5,
        run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> str:
        """Execute the web search"""
        try:
            # Check which search provider is configured
            if settings.use_duckduckgo:
                return self._search_duckduckgo(query, max_results)
            elif settings.tavily_api_key:
                return self._search_tavily(query, max_results)
            elif settings.brave_search_api_key:
                return self._search_brave(query, max_results)
            elif settings.serpapi_api_key:
                return self._search_serpapi(query, max_results)
            elif settings.serper_api_key:
                return self._search_serper(query, max_results)
            else:
                return "No search provider configured. Please set up at least one search API."
        except Exception as e:
            logger.error(f"Web search error: {e}")
            return f"Error performing web search: {str(e)}"
    
    def _search_duckduckgo(self, query: str, max_results: int) -> str:
        """Search using DuckDuckGo (free, no API key needed)"""
        try:
            from duckduckgo_search import DDGS
            
            results = []
            with DDGS() as ddgs:
                search_results = list(ddgs.text(query, max_results=max_results))
                
                for i, result in enumerate(search_results, 1):
                    results.append(
                        f"{i}. {result.get('title', 'No title')}\n"
                        f"   URL: {result.get('href', 'No URL')}\n"
                        f"   {result.get('body', 'No description')}\n"
                    )
            
            if results:
                return "\n".join(results)
            else:
                return "No results found."
                
        except ImportError:
            return "DuckDuckGo search not available. Install with: pip install duckduckgo-search"
        except Exception as e:
            logger.error(f"DuckDuckGo search error: {e}")
            return f"Error: {str(e)}"
    
    def _search_tavily(self, query: str, max_results: int) -> str:
        """Search using Tavily API"""
        try:
            from tavily import TavilyClient
            
            client = TavilyClient(api_key=settings.tavily_api_key)
            response = client.search(query, max_results=max_results)
            
            results = []
            for i, result in enumerate(response.get('results', []), 1):
                results.append(
                    f"{i}. {result.get('title', 'No title')}\n"
                    f"   URL: {result.get('url', 'No URL')}\n"
                    f"   {result.get('content', 'No content')}\n"
                )
            
            return "\n".join(results) if results else "No results found."
            
        except ImportError:
            return "Tavily not available. Install with: pip install tavily-python"
        except Exception as e:
            logger.error(f"Tavily search error: {e}")
            return f"Error: {str(e)}"
    
    def _search_brave(self, query: str, max_results: int) -> str:
        """Search using Brave Search API"""
        try:
            import requests
            
            url = "https://api.search.brave.com/res/v1/web/search"
            headers = {
                "Accept": "application/json",
                "X-Subscription-Token": settings.brave_search_api_key
            }
            params = {
                "q": query,
                "count": max_results
            }
            
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()
            
            results = []
            for i, result in enumerate(data.get('web', {}).get('results', []), 1):
                results.append(
                    f"{i}. {result.get('title', 'No title')}\n"
                    f"   URL: {result.get('url', 'No URL')}\n"
                    f"   {result.get('description', 'No description')}\n"
                )
            
            return "\n".join(results) if results else "No results found."
            
        except Exception as e:
            logger.error(f"Brave search error: {e}")
            return f"Error: {str(e)}"
    
    def _search_serpapi(self, query: str, max_results: int) -> str:
        """Search using SerpAPI"""
        try:
            from serpapi import GoogleSearch
            
            params = {
                "q": query,
                "api_key": settings.serpapi_api_key,
                "num": max_results
            }
            
            search = GoogleSearch(params)
            data = search.get_dict()
            
            results = []
            for i, result in enumerate(data.get('organic_results', []), 1):
                results.append(
                    f"{i}. {result.get('title', 'No title')}\n"
                    f"   URL: {result.get('link', 'No URL')}\n"
                    f"   {result.get('snippet', 'No description')}\n"
                )
            
            return "\n".join(results) if results else "No results found."
            
        except ImportError:
            return "SerpAPI not available. Install with: pip install google-search-results"
        except Exception as e:
            logger.error(f"SerpAPI search error: {e}")
            return f"Error: {str(e)}"
    
    def _search_serper(self, query: str, max_results: int) -> str:
        """Search using Serper.dev API"""
        try:
            import requests
            
            url = "https://google.serper.dev/search"
            headers = {
                "X-API-KEY": settings.serper_api_key,
                "Content-Type": "application/json"
            }
            payload = {
                "q": query,
                "num": max_results
            }
            
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
            
            results = []
            for i, result in enumerate(data.get('organic', []), 1):
                results.append(
                    f"{i}. {result.get('title', 'No title')}\n"
                    f"   URL: {result.get('link', 'No URL')}\n"
                    f"   {result.get('snippet', 'No description')}\n"
                )
            
            return "\n".join(results) if results else "No results found."
            
        except Exception as e:
            logger.error(f"Serper search error: {e}")
            return f"Error: {str(e)}"


# Create the tool instance
web_search_tool = WebSearchTool()