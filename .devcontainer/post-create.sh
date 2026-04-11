#!/bin/bash

# Post-create script for AI Agent Workshop dev container
# This script sets up Ollama, installs dependencies, and prepares the environment

set -e

echo "🚀 Setting up AI Agent Workshop environment..."

# Install Ollama
echo "📦 Installing Ollama..."
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama service in background
echo "🔄 Starting Ollama service..."
ollama serve &
OLLAMA_PID=$!

# Wait for Ollama to start
echo "⏳ Waiting for Ollama to be ready..."
sleep 5

# Pull the phi model
echo "🤖 Pulling phi model..."
ollama pull phi

# Stop the background Ollama service (it will be started by user when needed)
kill $OLLAMA_PID 2>/dev/null || true

# Install Python dependencies
echo "🐍 Installing Python dependencies..."
pip install --upgrade pip
pip install langchain langchain-community langchain-experimental duckduckgo-search pandas numpy openai

# Make scripts executable
echo "🔧 Making scripts executable..."
chmod +x download_data.sh

# Download datasets
echo "📊 Downloading datasets..."
./download_data.sh

echo "✅ Setup complete! Your AI Agent Workshop environment is ready."
echo ""
echo "To start Ollama: ollama serve"
echo "To run exercises: python my-first-agent/exercise_01_hello_agent.py"
echo ""
echo "Happy coding! 🎉"