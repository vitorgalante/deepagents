#!/bin/bash

# Quick Start Script for Deep Agents UI
# This script helps you get started with the UI quickly

echo "🚀 Deep Agents UI - Quick Start"
echo "================================"
echo ""

# Activate virtual environment if it exists
if [ -d ".venv" ]; then
    echo "🔧 Ativando ambiente virtual..."
    source .venv/bin/activate
    echo "✅ Ambiente virtual ativado"
    echo ""
elif [ -d "venv" ]; then
    echo "🔧 Ativando ambiente virtual..."
    source venv/bin/activate
    echo "✅ Ambiente virtual ativado"
    echo ""
fi

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found!"
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo "✅ Created .env file"
    echo ""
    echo "📝 Please edit .env and add your API keys:"
    echo "   - ANTHROPIC_API_KEY (required)"
    echo "   - TAVILY_API_KEY (recommended for search)"
    echo ""
    echo "Press Enter after you've added your API keys..."
    read
fi

# Check if dependencies are installed
echo "📦 Checking dependencies..."
if ! command -v langgraph &> /dev/null; then
    echo "⚠️  langgraph-cli not found. Installing dependencies..."
    python -m pip install -r requirements.txt
else
    # Verify that langgraph-api is installed (required for langgraph dev)
    if ! python -c "import langgraph_api" 2>/dev/null; then
        echo "⚠️  langgraph-api not found. Installing/updating langgraph-cli[inmem]..."
        python -m pip install -U "langgraph-cli[inmem]"
    else
        echo "✅ Dependencies OK"
    fi
fi

echo ""
echo "🎯 Starting LangGraph server..."
echo "   URL: http://127.0.0.1:2024"
echo "   Assistant ID: research"
echo ""
echo "💡 To start the UI (in another terminal):"
echo "   cd deep-agents-ui"
echo "   yarn dev"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start LangGraph server
langgraph dev
