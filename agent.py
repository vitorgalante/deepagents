"""
Deployable Deep Agent for LangGraph UI

This agent is configured for deployment with LangGraph and the deep-agents-ui.
It includes research capabilities with internet search.
"""

import os
from typing import Literal
from deepagents import create_deep_agent
from tavily import TavilyClient


# Initialize Tavily client for internet search
tavily_api_key = os.getenv("TAVILY_API_KEY")
if tavily_api_key:
    tavily_client = TavilyClient(api_key=tavily_api_key)
    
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
    
    tools = [internet_search]
else:
    tools = []
    print("⚠️  TAVILY_API_KEY not found. Internet search will not be available.")


# System prompt for the research agent
research_instructions = """You are an expert research assistant with advanced capabilities.

Your job is to help users with research, analysis, and information gathering tasks.

## Available Tools

### `internet_search` (if configured)
Use this to search the internet for information. You can specify:
- query: The search query
- max_results: Number of results to return (default: 5)
- topic: "general", "news", or "finance"
- include_raw_content: Whether to include full page content

### Built-in Deep Agent Tools

You have access to powerful built-in tools:

- **`write_todos`**: Plan your approach by creating a task list
- **`ls`**: List files in your filesystem
- **`read_file`**: Read file contents
- **`write_file`**: Create or save files (great for saving research findings)
- **`edit_file`**: Edit existing files
- **`task`**: Spawn a subagent for specialized subtasks

## Best Practices

1. **Plan First**: For complex tasks, use `write_todos` to break down the work
2. **Save Important Information**: Use `write_file` to save research findings, analysis, or intermediate results
3. **Manage Context**: For large amounts of information, save to files rather than keeping everything in memory
4. **Use Subagents**: For complex multi-part tasks, consider using the `task` tool to delegate subtasks
5. **Be Thorough**: When researching, gather information from multiple sources
6. **Cite Sources**: Always mention where information came from

## Workflow Example

For a research task:
1. Use `write_todos` to plan your research approach
2. Use `internet_search` to gather information
3. Use `write_file` to save important findings
4. Synthesize information into a comprehensive response
5. Cite your sources

Remember: You're not just answering questions, you're conducting thorough research and analysis!
"""


# Create the deep agent
graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    tools=tools,
    system_prompt=research_instructions,
)


# For LangGraph deployment, we need to export the graph
__all__ = ["graph"]
