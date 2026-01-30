#!/usr/bin/env python3
"""
Gaming Assistant Butler - Local Demo Launcher
Automatically sets up and runs the Streamlit demo
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_python():
    """Check if Python is available"""
    try:
        version = sys.version_info
        if version.major >= 3 and version.minor >= 8:
            print(f"✅ Python {version.major}.{version.minor} detected")
            return True
        else:
            print(f"❌ Python 3.8+ required, found {version.major}.{version.minor}")
            return False
    except Exception as e:
        print(f"❌ Python check failed: {e}")
        return False

def install_dependencies():
    """Install required Python packages"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", 
            "gaming_assistant_butler_streamlit/requirements.txt"
        ])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def start_streamlit():
    """Start the Streamlit application"""
    print("🚀 Starting Gaming Assistant Butler demo...")
    
    # Change to streamlit directory
    streamlit_dir = Path("gaming_assistant_butler_streamlit")
    if not streamlit_dir.exists():
        print("❌ Streamlit directory not found!")
        return False
    
    os.chdir(streamlit_dir)
    
    try:
        # Start Streamlit
        subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port=8501",
            "--server.address=localhost",
            "--browser.gatherUsageStats=false"
        ])
        
        print("✅ Streamlit server starting...")
        print("🌐 Opening browser in 3 seconds...")
        
        # Wait a moment then open browser
        time.sleep(3)
        webbrowser.open("http://localhost:8501")
        
        print("\n🎮 Gaming Assistant Butler Demo is now running!")
        print("📍 URL: http://localhost:8501")
        print("⏹️  Press Ctrl+C to stop the demo")
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to start Streamlit: {e}")
        return False

def main():
    """Main demo launcher"""
    print("🎮 Gaming Assistant Butler - Local Demo Launcher")
    print("=" * 50)
    
    # Check Python version
    if not check_python():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Start the demo
    if not start_streamlit():
        sys.exit(1)
    
    try:
        # Keep the script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Demo stopped. Thanks for trying Gaming Assistant Butler!")

if __name__ == "__main__":
    main()