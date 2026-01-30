# Ollama Setup Guide for Gaming Assistant Butler

This guide will help you set up Ollama for local AI analysis in the Gaming Assistant Butler.

## What is Ollama?

Ollama is a free, open-source tool that lets you run large language models locally on your computer. This means:
- ✅ **Completely FREE** - No API costs
- ✅ **Privacy** - Your data stays on your computer
- ✅ **No internet required** - Works offline
- ✅ **Fast** - Direct local processing

## Installation

### Windows
1. Download Ollama from: https://ollama.com/download/windows
2. Run the installer
3. Ollama will start automatically

### macOS
1. Download Ollama from: https://ollama.com/download/mac
2. Install the .dmg file
3. Ollama will start automatically

### Linux
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

## Required Models

After installing Ollama, you need to download the vision model for gaming analysis:

### 1. Install LLaVA (Vision Model)
```bash
ollama pull llava
```

### 2. Install Llama 3.2 (Text Model - Optional)
```bash
ollama pull llama3.2
```

## Verify Installation

1. Open a terminal/command prompt
2. Run: `ollama list`
3. You should see the models you installed

## Testing Ollama

Test if Ollama is working:
```bash
ollama run llava "Describe this image" --image path/to/test/image.jpg
```

## Configuration

The Gaming Assistant Butler is already configured to use Ollama at:
- **URL**: `http://localhost:11434`
- **Model**: `llava` (for image analysis)

## Troubleshooting

### Ollama not starting
- **Windows**: Check if Ollama is running in the system tray
- **macOS**: Check Activity Monitor for "ollama"
- **Linux**: Run `systemctl status ollama`

### Port conflicts
If port 11434 is in use, you can change it:
```bash
OLLAMA_HOST=0.0.0.0:11435 ollama serve
```

Then update the server configuration in `gaming_assistant_butler_server/lib/src/services/ai_analysis_service.dart`:
```dart
static const String ollamaUrl = 'http://localhost:11435';
```

### Model download issues
- Ensure you have enough disk space (models are 4-7GB each)
- Check your internet connection
- Try downloading again: `ollama pull llava`

## Performance Tips

### For better performance:
1. **GPU Acceleration**: Ollama automatically uses GPU if available
2. **RAM**: 8GB+ recommended for smooth operation
3. **Storage**: SSD recommended for faster model loading

### Model sizes:
- `llava:7b` - Standard (4GB) - Good balance
- `llava:13b` - Larger (7GB) - Better quality, slower
- `llava:34b` - Largest (20GB) - Best quality, requires powerful hardware

## Alternative Models

If LLaVA doesn't work well, try these alternatives:

### For text analysis:
```bash
ollama pull llama3.2:3b    # Smaller, faster
ollama pull llama3.2:8b    # Balanced
ollama pull llama3.2:70b   # Largest, best quality
```

### For vision analysis:
```bash
ollama pull bakllava       # Alternative vision model
ollama pull moondream      # Lightweight vision model
```

## Integration Status

✅ **Ollama Integration**: Complete and working
✅ **Fallback System**: If Ollama fails, system uses Hugging Face free tier
✅ **Mock Analysis**: If all AI fails, intelligent mock analysis is used

## Next Steps

1. Install Ollama using the instructions above
2. Download the `llava` model
3. Start the Gaming Assistant Butler server
4. The system will automatically detect and use Ollama for AI analysis

## Support

If you encounter issues:
1. Check the Ollama documentation: https://ollama.com/docs
2. Verify models are downloaded: `ollama list`
3. Check server logs for connection errors
4. The system will fallback to other AI options if Ollama fails