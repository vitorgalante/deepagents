"""
Multi-Model Agent Example

This example demonstrates how to use different LLM models with deep agents.
You can switch between Anthropic Claude, OpenAI GPT, and Google Gemini.
"""

from langchain.chat_models import init_chat_model
from deepagents import create_deep_agent
from config import Config


def create_agent_with_model(model_name: str, provider: str):
    """
    Create a deep agent with a specific model.
    
    Args:
        model_name: The model identifier
        provider: The provider name (anthropic, openai, google-genai)
    """
    print(f"\n🤖 Creating agent with {provider} - {model_name}")
    
    # Initialize the chat model
    model = init_chat_model(
        model=model_name,
        model_provider=provider,
    )
    
    # Create the agent
    agent = create_deep_agent(
        model=model,
        system_prompt="You are a helpful AI assistant. Respond concisely.",
    )
    
    return agent


def main():
    """Run agents with different models."""
    
    print("=" * 60)
    print("🌐 Multi-Model Agent Example")
    print("=" * 60)
    Config.print_status()
    print()
    
    # Define available models
    models = []
    
    # Anthropic Claude (default)
    if Config.validate_api_key("ANTHROPIC_API_KEY"):
        models.append({
            "name": "claude-sonnet-4-5-20250929",
            "provider": "anthropic",
            "label": "Claude Sonnet 4.5"
        })
    
    # OpenAI GPT
    if Config.validate_api_key("OPENAI_API_KEY"):
        models.append({
            "name": "gpt-4o",
            "provider": "openai",
            "label": "GPT-4o"
        })
    
    # Google Gemini
    if Config.validate_api_key("GOOGLE_API_KEY"):
        models.append({
            "name": "gemini-2.0-flash-exp",
            "provider": "google-genai",
            "label": "Gemini 2.0 Flash"
        })
    
    if not models:
        print("❌ No API keys found. Please set at least one API key in your .env file.")
        print("   Supported providers: Anthropic, OpenAI, Google")
        return
    
    # Test query
    query = "In one sentence, what makes deep agents different from regular agents?"
    
    print(f"\n📝 Test Query: {query}\n")
    print("=" * 60)
    
    # Test each available model
    for model_info in models:
        try:
            agent = create_agent_with_model(
                model_info["name"],
                model_info["provider"]
            )
            
            result = agent.invoke({
                "messages": [{"role": "user", "content": query}]
            })
            
            print(f"\n💬 {model_info['label']} Response:")
            print("-" * 60)
            print(result["messages"][-1].content)
            print()
            
        except Exception as e:
            print(f"❌ Error with {model_info['label']}: {e}\n")
    
    print("=" * 60)
    print("✅ Multi-model test complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
