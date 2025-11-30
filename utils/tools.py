"""
Reusable tools for Deep Agents.
This module provides custom tools that can be used across different agents.
"""

import os
from typing import Literal, Optional
from tavily import TavilyClient


def create_internet_search_tool(api_key: Optional[str] = None):
    """
    Create an internet search tool using Tavily.
    
    Args:
        api_key: Tavily API key. If not provided, will use TAVILY_API_KEY env var.
    
    Returns:
        A function that can be used as a tool for deep agents.
    """
    if api_key is None:
        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            raise ValueError(
                "TAVILY_API_KEY not found. Please set it in your .env file or pass it as an argument."
            )
    
    tavily_client = TavilyClient(api_key=api_key)
    
    def internet_search(
        query: str,
        max_results: int = 5,
        topic: Literal["general", "news", "finance"] = "general",
        include_raw_content: bool = False,
    ):
        """
        Run a web search using Tavily.
        
        Args:
            query: The search query
            max_results: Maximum number of results to return (default: 5)
            topic: The topic category for the search (default: "general")
            include_raw_content: Whether to include raw content (default: False)
        
        Returns:
            Search results from Tavily
        """
        return tavily_client.search(
            query,
            max_results=max_results,
            include_raw_content=include_raw_content,
            topic=topic,
        )
    
    return internet_search


def calculator(expression: str) -> float:
    """
    Safely evaluate a mathematical expression.
    
    Args:
        expression: A mathematical expression as a string (e.g., "2 + 2", "10 * 5")
    
    Returns:
        The result of the calculation
    
    Example:
        >>> calculator("2 + 2")
        4.0
    """
    try:
        # Only allow safe mathematical operations
        allowed_chars = set("0123456789+-*/()., ")
        if not all(c in allowed_chars for c in expression):
            raise ValueError("Invalid characters in expression")
        
        result = eval(expression, {"__builtins__": {}}, {})
        return float(result)
    except Exception as e:
        raise ValueError(f"Error evaluating expression: {e}")


def text_analyzer(text: str) -> dict:
    """
    Analyze text and return statistics.
    
    Args:
        text: The text to analyze
    
    Returns:
        A dictionary with text statistics
    """
    words = text.split()
    sentences = text.split('.')
    
    return {
        "character_count": len(text),
        "word_count": len(words),
        "sentence_count": len([s for s in sentences if s.strip()]),
        "average_word_length": sum(len(word) for word in words) / len(words) if words else 0,
    }


def get_all_custom_tools(include_search: bool = True):
    """
    Get all available custom tools.
    
    Args:
        include_search: Whether to include the internet search tool (requires API key)
    
    Returns:
        List of tool functions
    """
    tools = [calculator, text_analyzer]
    
    if include_search:
        try:
            tools.append(create_internet_search_tool())
        except ValueError:
            print("⚠️  Tavily API key not found. Internet search tool not included.")
    
    return tools
