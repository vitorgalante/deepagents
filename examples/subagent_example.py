"""
Subagent Example

This example demonstrates how deep agents can spawn subagents to delegate tasks.
Subagents are useful for:
- Isolating context for specific subtasks
- Parallel task execution
- Specialized processing
"""

from deepagents import create_deep_agent
from config import Config


def main():
    """Run an agent that demonstrates subagent spawning."""
    
    print("=" * 60)
    print("🤝 Subagent Spawning Example")
    print("=" * 60)
    Config.print_status()
    print()
    
    # Check for Anthropic API key
    try:
        Config.get_required_key("ANTHROPIC_API_KEY")
    except ValueError as e:
        print(f"❌ Error: {e}")
        return
    
    # System prompt explaining subagent usage
    system_prompt = """You are a project manager AI that coordinates complex tasks.

## Task Delegation with Subagents

You have access to the `task` tool which allows you to spawn subagents for specific subtasks.

### When to use subagents:
1. **Context Isolation**: When a subtask requires focused attention without the main context
2. **Parallel Work**: When multiple independent tasks can be done simultaneously
3. **Specialization**: When a subtask needs a different approach or expertise

### How to use the `task` tool:
- Provide a clear, specific task description
- The subagent will have its own context and can use all built-in tools
- Results from the subagent will be returned to you

Use subagents strategically to break down complex problems into manageable pieces.
"""
    
    # Create the agent
    print("Creating coordinator agent with subagent capabilities...")
    agent = create_deep_agent(
        model=Config.DEFAULT_MODEL,
        system_prompt=system_prompt,
    )
    
    # Complex task that benefits from delegation
    query = """I need help planning a technical presentation about AI agents. Please:

1. Create an outline for a 30-minute presentation
2. Suggest 5 key talking points about deep agents
3. Draft an introduction paragraph

Use subagents if you think it would help organize this work efficiently."""
    
    print(f"\n📝 Complex Task:\n{query}")
    print("\n🔄 Processing with potential subagent delegation...\n")
    print("💡 The agent may spawn subagents to handle different parts of this task.")
    print()
    
    # Run the agent
    result = agent.invoke({
        "messages": [{"role": "user", "content": query}]
    })
    
    # Print the response
    print("=" * 60)
    print("📊 Coordinated Result:")
    print("=" * 60)
    print(result["messages"][-1].content)
    print()
    
    print("=" * 60)
    print("💡 Note: Check the agent's reasoning to see if it used subagents.")
    print("   Subagents help manage complex tasks by breaking them into")
    print("   focused subtasks with isolated contexts.")
    print("=" * 60)


if __name__ == "__main__":
    main()
