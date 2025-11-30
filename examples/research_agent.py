"""
Research Agent Example

This example demonstrates a deep agent configured for research tasks.
It uses internet search, planning, and file management capabilities.
"""

import os
from deepagents import create_deep_agent
from config import Config
from utils.tools import create_internet_search_tool


def main():
    """Run a research agent."""
    
    print("=" * 60)
    print("🔬 Research Agent Example")
    print("=" * 60)
    Config.print_status()
    print()
    
    # Check for required API keys
    try:
        Config.get_required_key("ANTHROPIC_API_KEY")
        Config.get_required_key("TAVILY_API_KEY")
    except ValueError as e:
        print(f"❌ Error: {e}")
        return
    
    # Create internet search tool
    internet_search = create_internet_search_tool()
    
    # System prompt for research agent
    research_instructions = """You are an expert researcher and analyst.

Your job is to conduct thorough research on topics and write comprehensive, well-structured reports.

## Available Tools

### `internet_search`
Use this to search the internet for information. You can specify:
- query: The search query
- max_results: Number of results to return (default: 5)
- topic: "general", "news", or "finance"
- include_raw_content: Whether to include full page content

### Built-in Tools
You also have access to:
- `write_todos`: Plan your research approach
- `write_file`: Save research findings
- `read_file`: Review saved information
- `edit_file`: Update your research notes
- `task`: Delegate subtasks to specialized subagents

## Research Process
1. Use `write_todos` to plan your research approach
2. Use `internet_search` to gather information
3. Use `write_file` to save important findings
4. Synthesize information into a clear, well-organized report
5. Cite your sources
"""
    
    # Create the research agent
    print("Creating research agent with internet search capabilities...")
    agent = create_deep_agent(
        model=Config.DEFAULT_MODEL,
        tools=[internet_search],
        system_prompt=research_instructions,
    )
    
    # Research query
    query = """Research the topic of 'LangChain Deep Agents' and write a brief report covering:
1. What are Deep Agents?
2. Key capabilities and features
3. Main use cases
4. How they differ from regular agents

Keep the report concise but informative."""
    
    print(f"\n📝 Research Query:\n{query}")
    print("\n🔄 Researching... (this may take a minute)\n")
    
    # Run the agent
    result = agent.invoke({
        "messages": [{"role": "user", "content": query}]
    })
    
    # Print the response
    print("=" * 60)
    print("📊 Research Report:")
    print("=" * 60)
    print(result["messages"][-1].content)
    print()
    
    # Note about agent filesystem
    print("=" * 60)
    print("💡 Note: The agent may have created files in its filesystem")
    print("   to manage context. Check the 'agent_filesystem/' directory")
    print("   to see any files the agent created during research.")
    print("=" * 60)


if __name__ == "__main__":
    main()
