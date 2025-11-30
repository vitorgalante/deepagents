"""
Configuration management for Deep Agents project.
Loads and validates environment variables.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for managing API keys and settings."""
    
    # API Keys
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    
    # LangSmith (optional)
    LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
    LANGSMITH_PROJECT = os.getenv("LANGSMITH_PROJECT", "deep-agents-project")
    
    # Default model
    DEFAULT_MODEL = "claude-sonnet-4-5-20250929"
    
    # Project paths
    PROJECT_ROOT = Path(__file__).parent
    EXAMPLES_DIR = PROJECT_ROOT / "examples"
    UTILS_DIR = PROJECT_ROOT / "utils"
    DOCS_DIR = PROJECT_ROOT / "docs"
    
    @classmethod
    def validate_api_key(cls, key_name: str) -> bool:
        """Check if an API key is set."""
        key = getattr(cls, key_name, None)
        return key is not None and key != ""
    
    @classmethod
    def get_required_key(cls, key_name: str) -> str:
        """Get a required API key or raise an error."""
        key = getattr(cls, key_name, None)
        if not key:
            raise ValueError(
                f"{key_name} not found. Please set it in your .env file. "
                f"See .env.example for reference."
            )
        return key
    
    @classmethod
    def print_status(cls):
        """Print configuration status."""
        print("🔧 Configuration Status:")
        print(f"  Anthropic API Key: {'✓ Set' if cls.validate_api_key('ANTHROPIC_API_KEY') else '✗ Not set'}")
        print(f"  OpenAI API Key: {'✓ Set' if cls.validate_api_key('OPENAI_API_KEY') else '✗ Not set'}")
        print(f"  Google API Key: {'✓ Set' if cls.validate_api_key('GOOGLE_API_KEY') else '✗ Not set'}")
        print(f"  Tavily API Key: {'✓ Set' if cls.validate_api_key('TAVILY_API_KEY') else '✗ Not set'}")
        print(f"  Default Model: {cls.DEFAULT_MODEL}")


if __name__ == "__main__":
    Config.print_status()
