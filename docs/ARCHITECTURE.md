# Deep Agents Architecture

## Overview

Deep Agents are built on top of LangGraph and provide a high-level abstraction for creating agents that can:
- Plan and decompose complex tasks
- Manage large amounts of context through file systems
- Delegate work to specialized subagents
- Persist memory across conversations

## Core Components

### 1. Agent Harness

The agent harness is the core execution engine that:
- Manages the agent's execution loop
- Handles tool calling and responses
- Maintains conversation state
- Coordinates with middleware

### 2. Middleware System

Deep agents use a middleware architecture that provides built-in capabilities:

#### Planning Middleware
- Provides the `write_todos` tool
- Helps agents break down complex tasks
- Maintains a task list that guides execution

#### File System Middleware
- Provides file management tools: `ls`, `read_file`, `write_file`, `edit_file`
- Allows agents to offload large context to files
- Enables persistent storage across invocations
- Each agent gets its own isolated filesystem

#### Subagent Middleware
- Provides the `task` tool
- Enables spawning specialized subagents
- Manages context isolation
- Handles communication between parent and child agents

### 3. Built-in Tools

All deep agents automatically have access to:

```python
# Planning
write_todos(todos: list[str]) -> None
# Update the agent's task list

# File System
ls(path: str = ".") -> list[str]
# List files and directories

read_file(path: str) -> str
# Read file contents

write_file(path: str, content: str) -> None
# Create or overwrite a file

edit_file(path: str, instructions: str) -> None
# Edit an existing file with natural language instructions

# Subagents
task(description: str, context: Optional[str] = None) -> str
# Spawn a subagent to handle a specific task
```

## Execution Flow

```mermaid
graph TD
    A[User Input] --> B[Agent Harness]
    B --> C{Needs Planning?}
    C -->|Yes| D[write_todos]
    C -->|No| E{Needs Tools?}
    D --> E
    E -->|Custom Tools| F[Execute Custom Tool]
    E -->|File System| G[File Operations]
    E -->|Subagent| H[Spawn Subagent]
    E -->|No| I[Generate Response]
    F --> J{Task Complete?}
    G --> J
    H --> J
    I --> J
    J -->|No| E
    J -->|Yes| K[Return Result]
```

## How Deep Agents Differ from Regular Agents

| Feature | Regular Agents | Deep Agents |
|---------|---------------|-------------|
| **Planning** | Manual or limited | Built-in with `write_todos` |
| **Context Management** | Limited by token window | File system for unlimited context |
| **Task Delegation** | Single agent only | Subagent spawning |
| **Memory** | Conversation only | Persistent file storage |
| **Complexity Handling** | Struggles with multi-step | Designed for complex tasks |

## When to Use Deep Agents

### ✅ Good Use Cases

1. **Research Tasks**
   - Gathering information from multiple sources
   - Synthesizing large amounts of data
   - Creating comprehensive reports

2. **Multi-Step Workflows**
   - Tasks requiring planning and execution
   - Complex decision trees
   - Iterative refinement

3. **Large Context Tasks**
   - Processing documents larger than token limits
   - Maintaining state across long conversations
   - Building knowledge bases

4. **Specialized Processing**
   - Tasks benefiting from different specialized agents
   - Parallel execution of subtasks
   - Context isolation for focused work

### ❌ When Not to Use

1. **Simple Queries**
   - Single-turn Q&A
   - Basic calculations
   - Simple tool calls

2. **Real-time Requirements**
   - Planning and file operations add overhead
   - Use regular agents for speed-critical tasks

3. **Minimal Context**
   - Tasks that fit comfortably in token window
   - No need for persistent storage

## Customization Options

### Model Selection

```python
# Use default model (Claude)
agent = create_deep_agent()

# Use specific model string
agent = create_deep_agent(model="gpt-4o")

# Use LangChain model object
from langchain.chat_models import init_chat_model
model = init_chat_model(model="gemini-2.0-flash-exp", model_provider="google-genai")
agent = create_deep_agent(model=model)
```

### System Prompt

```python
agent = create_deep_agent(
    system_prompt="""You are an expert researcher.
    Use the internet_search tool to gather information.
    Use write_file to save important findings.
    Create a comprehensive report."""
)
```

### Custom Tools

```python
def my_tool(param: str) -> str:
    """Tool description for the agent."""
    return result

agent = create_deep_agent(
    tools=[my_tool, another_tool]
)
```

## Integration with LangChain Ecosystem

### LangGraph
- Deep agents are built on LangGraph
- Provides graph execution and state management
- Enables complex workflows

### LangSmith
- Full observability of agent execution
- Trace planning, tool calls, and subagents
- Evaluate agent performance
- Deploy to production

### LangChain Tools
- All LangChain tools are compatible
- Easy integration with existing toolchains
- Rich ecosystem of pre-built tools

## Best Practices

### 1. Clear System Prompts
- Explain available tools and when to use them
- Provide examples of good task decomposition
- Set clear success criteria

### 2. Appropriate Tool Selection
- Don't overwhelm with too many tools
- Choose tools that complement each other
- Document tool usage in system prompt

### 3. Subagent Usage
- Use for context isolation
- Delegate well-defined subtasks
- Avoid excessive nesting (2-3 levels max)

### 4. File System Management
- Use files for large context
- Organize with clear naming
- Clean up temporary files when done

### 5. Error Handling
- Validate API keys before execution
- Provide helpful error messages
- Gracefully handle tool failures

## Performance Considerations

- **Planning overhead**: `write_todos` adds 1-2 LLM calls
- **File operations**: I/O operations add latency
- **Subagents**: Each subagent is a full agent invocation
- **Token usage**: Planning and file operations use tokens

**Optimization tips:**
- Use subagents sparingly
- Keep files reasonably sized
- Provide focused system prompts
- Use appropriate models (faster models for simple subtasks)

## Security Considerations

- API keys should be in environment variables
- Never commit `.env` files
- File system is isolated per agent
- Custom tools should validate inputs
- Be cautious with code execution tools

---

For more information, see the [official LangChain Deep Agents documentation](https://docs.langchain.com/oss/python/deepagents/overview).
