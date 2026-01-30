# 🎮 Gaming Assistant Butler

A comprehensive Flutter application powered by Serverpod that revolutionizes gaming experience through intelligent screen recording, **100% free AI-powered analysis**, and personalized recommendations. Built entirely in Dart, showcasing Flutter's cross-platform capabilities and Serverpod's backend power.

## 🚀 Features

### 🎯 Core Functionality
- **10-Second Screen Recording**: Capture gameplay moments with cross-platform recording
- **Free AI-Powered Analysis**: Local AI analysis using Ollama (completely free)
- **Game-Specific Context Input**: Enhanced UI with rank-specific quick tips
- **Personalized Recommendations**: AI-generated coaching based on gameplay patterns
- **Interactive Dashboard**: Performance analytics with charts and trends

### 🎮 Supported Games
- **Valorant**: Crosshair placement, utility usage, positioning analysis
- **CS2**: Economy management, spray patterns, map strategies
- **Apex Legends**: Third-party avoidance, rotation optimization, positioning
- **Overwatch 2**: Role-specific positioning, cooldown management, team coordination

### 📱 Cross-Platform Support
- **Flutter Mobile**: iOS and Android with touch-optimized UI
- **Flutter Desktop**: Windows, macOS, Linux with advanced features
- **Flutter Web**: Browser-based dashboard with full functionality
- **Streamlit Dashboard**: Alternative web interface for quick demos

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Flutter App   │    │ Serverpod Server│    │   Free AI APIs  │
│                 │    │                 │    │                 │
│ • Screen Record │◄──►│ • Video Process │◄──►│ • Ollama (Local)│
│ • Context Input │    │ • AI Integration│    │ • Hugging Face  │
│ • Dashboard     │    │ • Recommendations│    │ • Mock Fallback │
│ • Analytics     │    │ • Database      │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Streamlit UI   │    │   PostgreSQL    │    │   File Storage  │
│                 │    │                 │    │                 │
│ • Web Dashboard │    │ • Sessions      │    │ • Video Files   │
│ • Demo Mode     │    │ • Analysis      │    │ • Screenshots   │
│ • Visualizations│    │ • Users         │    │ • Voice Records │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🛠️ Technology Stack

### Frontend
- **Flutter 3.24+**: Cross-platform UI framework
- **Provider**: State management
- **fl_chart**: Data visualization
- **image_picker**: Media capture
- **http**: API communication

### Backend
- **Serverpod 2.0+**: Dart backend framework
- **PostgreSQL**: Primary database
- **Redis**: Caching and sessions
- **Ollama**: Free local AI analysis
- **Docker**: Containerization

### Additional
- **Streamlit**: Alternative web dashboard
- **GitHub Actions**: CI/CD pipeline
- **Docker Compose**: Local development

## 🚀 Quick Start

### Prerequisites
- Flutter 3.24+
- Dart SDK 3.5+
- PostgreSQL 15+
- Docker & Docker Compose (optional)

### Option 1: Docker Compose (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd gaming-assistant-butler

# Start all services
docker-compose up -d

# Access the applications
# Flutter Web: http://localhost:3000 (after building)
# Serverpod API: http://localhost:8080
# Streamlit Dashboard: http://localhost:8501
# PostgreSQL: localhost:5432
```

### Option 2: Manual Setup

#### 1. Database Setup
```bash
# Install PostgreSQL
# Create database
createdb gaming_assistant_butler_dev

# Run migrations
psql -d gaming_assistant_butler_dev -f gaming_assistant_butler_server/migrations/001_initial_schema.sql
```

#### 2. Serverpod Backend
```bash
cd gaming_assistant_butler_server

# Install dependencies
dart pub get

# Start the server
dart run bin/main.dart
```

#### 3. Flutter App
```bash
cd gaming_assistant_butler_flutter

# Install dependencies
flutter pub get

# Run on desired platform
flutter run -d chrome    # Web
flutter run -d windows   # Desktop
flutter run              # Mobile (with device connected)
```

#### 4. Streamlit Dashboard
```bash
cd gaming_assistant_butler_streamlit

# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run app.py
```

## 📱 Usage Guide

### 1. Context Input
1. **Select Your Game**: Choose from Valorant, CS2, Apex, or Overwatch
2. **Pick Quick Tips**: Select rank-specific common issues
3. **Add Details**: Provide additional context about your gameplay
4. **Upload Media**: Add screenshots or voice notes (optional)
5. **Submit**: Start the analysis process

### 2. Screen Recording
1. **Prepare**: Make sure your game is visible on screen
2. **Record**: Click the record button for 10-second capture
3. **Wait**: Recording automatically stops after 10 seconds
4. **Process**: Video is sent for AI analysis

### 3. Dashboard Analytics
- **Overview**: Session count, accuracy, reaction time, improvement score
- **Analytics**: Performance trends with interactive charts
- **Recommendations**: Personalized coaching tips with action items

### 4. Game-Specific Features

#### Valorant
- Crosshair placement analysis
- Utility usage optimization
- Agent-specific recommendations
- Rank-based positioning tips

#### CS2
- Economy management guidance
- Spray pattern improvement
- Map-specific strategies
- Anti-eco tactics

#### Apex Legends
- Third-party avoidance
- Rotation optimization
- Legend-specific positioning
- High ground advantage

#### Overwatch 2
- Role-specific positioning
- Cooldown management
- Team coordination
- Priority target focus

## 🧪 Testing

### Unit Tests
```bash
# Flutter tests
cd gaming_assistant_butler_flutter
flutter test

# Serverpod tests
cd gaming_assistant_butler_server
dart test
```

### Property-Based Tests
```bash
# Run property tests (100 iterations each)
flutter test test/property_tests/
dart test test/property_tests/
```

### Integration Tests
```bash
# Flutter integration tests
cd gaming_assistant_butler_flutter
flutter test integration_test/
```

## 🔧 Configuration

### Environment Variables
```bash
# Optional for enhanced features
DATABASE_HOST=your_database_host
DATABASE_NAME=your_database_name
DATABASE_USERNAME=your_username
DATABASE_PASSWORD=your_password

# Optional
REDIS_HOST=your_redis_host
REDIS_PASSWORD=your_redis_password
STORAGE_BUCKET=your_storage_bucket
```

### Development vs Production
- **Development**: Uses intelligent mock responses, local database, hot reload
- **Production**: Ollama AI integration, cloud database, optimized builds

## 📊 Performance Metrics

### Analysis Speed
- **Mock Analysis**: < 100ms
- **Ollama AI Analysis**: < 30 seconds (local processing)
- **Dashboard Load**: < 3 seconds

### Supported Formats
- **Video**: MP4, WebM, MOV
- **Images**: PNG, JPG, JPEG
- **Audio**: WAV, MP3, M4A

## 🚀 Deployment

### Streamlit Cloud
1. Push code to GitHub
2. Connect repository to Streamlit Cloud
3. Deploy `gaming_assistant_butler_streamlit/app.py`
4. Access via public URL

### Flutter Web
```bash
flutter build web --release
# Deploy to Firebase Hosting, Netlify, or Vercel
```

### Serverpod Production
```bash
# Build Docker image
docker build -t gaming-butler-server ./gaming_assistant_butler_server

# Deploy to cloud provider
# Configure environment variables
# Set up database and Redis
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow Dart/Flutter style guide
- Write tests for new features
- Update documentation
- Ensure cross-platform compatibility

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Flutter Team**: For the amazing cross-platform framework
- **Serverpod Team**: For the powerful Dart backend framework
- **Ollama Team**: For free local AI capabilities
- **Gaming Community**: For inspiration and feedback

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/your-repo/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-repo/discussions)
- **Email**: support@gaming-assistant-butler.com

---

**🎮 Ready to level up your gaming? Start analyzing your gameplay today!**