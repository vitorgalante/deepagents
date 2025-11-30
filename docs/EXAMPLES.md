# Examples Guide

Detailed explanation of each example in this project, including use cases and learning objectives.

## Table of Contents

1. [Basic Agent](#1-basic-agent)
2. [Research Agent](#2-research-agent)
3. [Custom Tools Agent](#3-custom-tools-agent)
4. [Multi-Model Agent](#4-multi-model-agent)
5. [Subagent Example](#5-subagent-example)

---

## 1. Basic Agent

**File:** `examples/basic_agent.py`

**Learning Objectives:**
- Understand minimal deep agent setup
- Learn basic invocation pattern
- See configuration validation in action

**What It Does:**
Creates the simplest possible deep agent with default settings and runs a basic query.

**Key Code:**
```python
agent = create_deep_agent(
    model=Config.DEFAULT_MODEL,
    system_prompt="You are a helpful AI assistant."
)

result = agent.invoke({
    "messages": [{"role": "user", "content": query}]
})
```

**When to Use This Pattern:**
- Learning deep agents for the first time
- Simple tasks that don't require custom tools
- Quick prototyping

**Expected Output:**
A straightforward response to the query with minimal overhead.

---

## 2. Research Agent

**File:** `examples/research_agent.py`

**Learning Objectives:**
- Integrate external tools (Tavily search)
- Use file system for context management
- Write effective system prompts for complex tasks
- Understand planning and task decomposition

**What It Does:**
Creates an agent configured for research tasks with internet search capabilities. The agent can:
- Search the internet using Tavily
- Plan research approach with `write_todos`
- Save findings to files with `write_file`
- Synthesize information into reports

**Key Code:**
```python
internet_search = create_internet_search_tool()

agent = create_deep_agent(
    model=Config.DEFAULT_MODEL,
    tools=[internet_search],
    system_prompt=research_instructions,
)
```

**System Prompt Strategy:**
The system prompt explains:
- Available tools and their parameters
- Research process workflow
- When to use each tool
- Expected output format

**When to Use This Pattern:**
- Information gathering tasks
- Market research
- Competitive analysis
- Literature reviews
- Fact-checking

**Expected Behavior:**
1. Agent uses `write_todos` to plan research
2. Calls `internet_search` multiple times
3. May use `write_file` to save findings
4. Synthesizes information into coherent report

**Files Created:**
Check `agent_filesystem/` directory for files the agent created during research.

---

## 3. Custom Tools Agent

**File:** `examples/custom_tools_agent.py`

**Learning Objectives:**
- Create custom tools for agents
- Understand tool function signatures
- Write tool docstrings that guide agent behavior
- Combine multiple tools effectively

**What It Does:**
Demonstrates two custom tools:
- `calculator`: Safe mathematical expression evaluation
- `text_analyzer`: Text statistics and analysis

**Key Code:**
```python
def calculator(expression: str) -> float:
    """Safely evaluate a mathematical expression."""
    # Implementation with safety checks
    return result

agent = create_deep_agent(
    tools=[calculator, text_analyzer],
    system_prompt=system_prompt,
)
```

**Tool Design Principles:**
1. **Clear docstrings**: The agent reads these to understand tool usage
2. **Type hints**: Help with parameter validation
3. **Error handling**: Return helpful error messages
4. **Safety**: Validate inputs (especially for calculator)

**When to Use This Pattern:**
- Domain-specific operations
- Integration with existing systems
- Custom data processing
- Specialized calculations

**Creating Your Own Tools:**
```python
def my_custom_tool(param1: str, param2: int = 5) -> dict:
    """
    Clear description of what the tool does.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter (default: 5)
    
    Returns:
        Description of return value
    """
    # Your implementation
    return result
```

---

## 4. Multi-Model Agent

**File:** `examples/multi_model_agent.py`

**Learning Objectives:**
- Use different LLM providers
- Understand model initialization
- Compare model behaviors
- Handle multiple API configurations

**What It Does:**
Creates agents with different models (Claude, GPT, Gemini) and compares their responses to the same query.

**Key Code:**
```python
from langchain.chat_models import init_chat_model

model = init_chat_model(
    model="gpt-4o",
    model_provider="openai",
)

agent = create_deep_agent(model=model)
```

**Supported Models:**

| Provider | Model | API Key Required |
|----------|-------|------------------|
| Anthropic | claude-sonnet-4-5-20250929 | ANTHROPIC_API_KEY |
| OpenAI | gpt-4o, gpt-4-turbo | OPENAI_API_KEY |
| Google | gemini-2.0-flash-exp | GOOGLE_API_KEY |

**When to Use This Pattern:**
- Comparing model capabilities
- Cost optimization (different models have different pricing)
- Fallback strategies
- Model-specific features

**Model Selection Criteria:**
- **Speed**: Gemini Flash, GPT-4o-mini
- **Quality**: Claude Opus, GPT-4o
- **Cost**: Gemini Flash, Claude Haiku
- **Context window**: Claude (200k), GPT-4-turbo (128k)

---

## 5. Subagent Example

**File:** `examples/subagent_example.py`

**Learning Objectives:**
- Understand subagent spawning
- Learn when to delegate tasks
- See context isolation in action
- Coordinate complex workflows

**What It Does:**
Creates a coordinator agent that can spawn subagents for specific subtasks using the built-in `task` tool.

**Key Concepts:**

### When to Use Subagents

1. **Context Isolation**
   - Subtask needs focused attention
   - Avoid polluting main agent's context
   - Example: Analyzing one section of a large document

2. **Parallel Work**
   - Multiple independent tasks
   - Can be done simultaneously
   - Example: Researching multiple topics

3. **Specialization**
   - Different subtasks need different approaches
   - Specialized system prompts
   - Example: One subagent for data analysis, another for visualization

### How Subagents Work

```python
# Parent agent uses the task tool
task(
    description="Analyze the sentiment of customer reviews",
    context="Reviews: [list of reviews]"
)

# This spawns a new agent with:
# - Its own context (isolated from parent)
# - Access to all built-in tools
# - Can spawn its own subagents (careful with depth!)
```

**System Prompt Strategy:**
The parent agent's prompt explains:
- When to use subagents
- How to delegate effectively
- What makes a good subtask

**When to Use This Pattern:**
- Complex multi-part tasks
- Tasks requiring different expertise
- Large-scale analysis
- Workflow orchestration

**Best Practices:**
- Keep subtask descriptions clear and specific
- Limit nesting depth (2-3 levels max)
- Use for genuinely independent subtasks
- Consider cost (each subagent is a full invocation)

**Avoid Subagents When:**
- Simple sequential tasks
- Subtasks need shared context
- Real-time performance is critical
- Cost is a major concern

---

## Running the Examples

### Prerequisites Check
```bash
# Verify configuration
python config.py
```

### Run Individual Examples
```bash
# Basic
python examples/basic_agent.py

# Research (requires TAVILY_API_KEY)
python examples/research_agent.py

# Custom tools
python examples/custom_tools_agent.py

# Multi-model (requires multiple API keys)
python examples/multi_model_agent.py

# Subagents
python examples/subagent_example.py
```

### Modify Examples

All examples are designed to be easily modified:

1. **Change the query**: Edit the `query` variable
2. **Adjust system prompt**: Modify behavior and instructions
3. **Add more tools**: Import from `utils.tools` or create your own
4. **Switch models**: Change the `model` parameter

## Next Steps

After understanding these examples:

1. **Combine Patterns**: Create an agent that uses multiple patterns
2. **Build Custom Tools**: Create tools specific to your domain
3. **Add Memory**: Explore persistent memory across sessions
4. **Deploy**: Learn about production deployment with LangSmith

## Additional Resources

- [Official Deep Agents Docs](https://docs.langchain.com/oss/python/deepagents/overview)
- [LangChain Tools](https://python.langchain.com/docs/integrations/tools/)
- [LangSmith Observability](https://docs.langchain.com/langsmith/observability)
- [Architecture Guide](ARCHITECTURE.md)

---

**Happy building with Deep Agents! 🚀**
