"""
Deep Agent - Main Example

This is an improved version of the basic deep agent.
For more examples, see the examples/ directory.
"""

from deepagents import create_deep_agent
from config import Config


def main():
    """Run the main deep agent example."""
    
    print("=" * 60)
    print("🤖 Deep Agent - Main Example")
    print("=" * 60)
    
    # Check configuration
    Config.print_status()
    print()
    
    # Verify API key
    try:
        Config.get_required_key("ANTHROPIC_API_KEY")
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("\n💡 Tip: Copy .env.example to .env and add your API keys")
        return
    
    # Create agent with default settings
    print("Creating deep agent...")
    agent = create_deep_agent(
        model=Config.DEFAULT_MODEL,
        system_prompt="You are a helpful AI assistant with advanced capabilities.",
    )
    
    # Example query
    query = "What are the key capabilities of deep agents? List them briefly."
    
    print(f"\n📝 Query: {query}")
    print("\n🔄 Processing...\n")
    
    # Invoke the agent
    result = agent.invoke({
        "messages": [{"role": "user", "content": query}]
    })
    
    # Display response
    print("=" * 60)
    print("💬 Agent Response:")
    print("=" * 60)
    print(result["messages"][-1].content)
    print()
    
    print("=" * 60)
    print("✅ Example complete!")
    print("\n💡 Explore more examples in the examples/ directory:")
    print("   - examples/basic_agent.py - Simplest usage")
    print("   - examples/research_agent.py - Internet search & research")
    print("   - examples/custom_tools_agent.py - Custom tool integration")
    print("   - examples/multi_model_agent.py - Multiple LLM providers")
    print("   - examples/subagent_example.py - Task delegation")
    print("=" * 60)


if __name__ == "__main__":
    main()