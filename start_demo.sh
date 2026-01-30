#!/bin/bash

echo "🎮 Gaming Assistant Butler - Local Demo Launcher"
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✅ Python detected"

# Navigate to streamlit directory
cd gaming_assistant_butler_streamlit

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed successfully"
echo "🚀 Starting Gaming Assistant Butler demo..."

# Open browser (works on macOS and Linux)
if command -v open &> /dev/null; then
    # macOS
    sleep 3 && open http://localhost:8501 &
elif command -v xdg-open &> /dev/null; then
    # Linux
    sleep 3 && xdg-open http://localhost:8501 &
fi

echo "🌐 Demo will open in your browser at: http://localhost:8501"
echo "⏹️  Press Ctrl+C to stop the demo"

# Start Streamlit
streamlit run app.py --server.port=8501 --server.address=localhost --browser.gatherUsageStats=false