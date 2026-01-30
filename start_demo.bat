@echo off
echo 🎮 Gaming Assistant Butler - Local Demo Launcher
echo ==================================================

echo � Checking Ollama installation...
ollama --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  Ollama not found! Installing Ollama for AI features...
    echo 📖 Please install Ollama from: https://ollama.com/download/windows
    echo 💡 After installation, run: ollama pull llava
    echo 🔄 You can continue with the demo - it will use fallback AI
    pause
) else (
    echo ✅ Ollama found
    echo 🤖 Checking for LLaVA model...
    ollama list | findstr "llava" >nul 2>&1
    if %errorlevel% neq 0 (
        echo � Downloading LLaVA model for AI analysis...
        echo 💡 This may take a few minutes (4GB download)
        ollama pull llava
    ) else (
        echo ✅ LLaVA model ready
    )
)

echo 📦 Installing dependencies...
cd gaming_assistant_butler_streamlit
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed successfully
echo 🚀 Starting Gaming Assistant Butler demo...

echo 🌐 Opening browser...
start http://localhost:8501

echo ✅ Starting Streamlit server...
streamlit run app.py --server.port=8501 --server.address=localhost --browser.gatherUsageStats=false

pause