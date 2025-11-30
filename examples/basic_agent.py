"""
Basic Deep Agent Example

This is the simplest possible deep agent implementation.
It demonstrates the core functionality with minimal setup.
"""

from deepagents import create_deep_agent
from config import Config


def main():
    """Run a basic deep agent."""
    
    # Print configuration status
    print("=" * 60)
    print("🤖 Basic Deep Agent Example")
    print("=" * 60)
    Config.print_status()
    print()
    
    # Check for Anthropic API key (required for default model)
    try:
        Config.get_required_key("ANTHROPIC_API_KEY")
    except ValueError as e:
        print(f"❌ Error: {e}")
        return
    
    # Create a basic deep agent with default settings
    print("Creating deep agent...")
    agent = create_deep_agent(
        model=Config.DEFAULT_MODEL,
        system_prompt="You are a helpful AI assistant."
    )
    
    # Run a simple query
    query = "What is 15 multiplied by 23? Please show your work."
    print(f"\n📝 Query: {query}")
    print("\n🔄 Processing...\n")
    
    result = agent.invoke({
        "messages": [{"role": "user", "content": query}]
    })
    
    # Print the response
    print("=" * 60)
    print("💬 Agent Response:")
    print("=" * 60)
    print(result["messages"][-1].content)
    print()


if __name__ == "__main__":
    main()
