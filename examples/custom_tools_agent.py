"""
Custom Tools Agent Example

This example demonstrates how to create and use custom tools with deep agents.
"""

from deepagents import create_deep_agent
from config import Config
from utils.tools import calculator, text_analyzer


def main():
    """Run an agent with custom tools."""
    
    print("=" * 60)
    print("🛠️  Custom Tools Agent Example")
    print("=" * 60)
    Config.print_status()
    print()
    
    # Check for Anthropic API key
    try:
        Config.get_required_key("ANTHROPIC_API_KEY")
    except ValueError as e:
        print(f"❌ Error: {e}")
        return
    
    # System prompt explaining available tools
    system_prompt = """You are a helpful assistant with access to specialized tools.

## Available Custom Tools

### `calculator`
Safely evaluate mathematical expressions.
- Input: A mathematical expression as a string (e.g., "2 + 2", "10 * 5")
- Output: The numerical result

### `text_analyzer`
Analyze text and return statistics.
- Input: Text to analyze
- Output: Dictionary with character_count, word_count, sentence_count, and average_word_length

Use these tools when appropriate to help users with calculations and text analysis.
"""
    
    # Create agent with custom tools
    print("Creating agent with custom tools (calculator, text_analyzer)...")
    agent = create_deep_agent(
        model=Config.DEFAULT_MODEL,
        tools=[calculator, text_analyzer],
        system_prompt=system_prompt,
    )
    
    # Example queries
    queries = [
        "Calculate the result of (123 + 456) * 2",
        "Analyze this text: 'Deep agents are powerful AI systems that can plan, use tools, and manage complex tasks efficiently.'",
    ]
    
    for i, query in enumerate(queries, 1):
        print(f"\n{'=' * 60}")
        print(f"📝 Query {i}: {query}")
        print(f"{'=' * 60}")
        print("🔄 Processing...\n")
        
        result = agent.invoke({
            "messages": [{"role": "user", "content": query}]
        })
        
        print("💬 Agent Response:")
        print("-" * 60)
        print(result["messages"][-1].content)
        print()


if __name__ == "__main__":
    main()
