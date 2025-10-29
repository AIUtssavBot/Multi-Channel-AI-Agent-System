# 🤖 JARVIS AI - Multi-Agent Voice System

A sophisticated AI system inspired by Iron Man's JARVIS, featuring voice interaction, multiple specialized AI agents, and a stunning 3D interface.

## 🌟 Features

- 🎤 **Voice-First Interface** - Natural voice interaction like JARVIS
- 🤖 **6 Specialized AI Agents** - Research, Code, Analysis, Creative, Assistant, System
- 🎨 **3D Animated Orb** - Beautiful Three.js visualization
- ⚡ **Real-Time Streaming** - Fast, responsive interactions
- 📁 **Smart File Upload** - Contextual file requests
- 💾 **Intelligent Caching** - Faster repeat queries
- 🧠 **Conversation Memory** - Context-aware responses

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Redis (optional, for caching)

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env and add your API keys

# Run server
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Setup environment
echo "REACT_APP_API_URL=http://localhost:8000" > .env

# Start development server
npm start
```

### Docker Setup (Recommended)

```bash
# Copy environment file
cp backend/.env.example backend/.env
# Edit backend/.env with your API keys

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## 📋 API Keys Required

1. **OpenAI** - Get from https://platform.openai.com/api-keys
2. **Anthropic** (Optional) - Get from https://console.anthropic.com/
3. **Brave Search** (Optional) - Get from https://api.search.brave.com/

## 🎯 Usage

1. **Open browser** to http://localhost:3000
2. **Click the microphone** button
3. **Speak your query** naturally
4. **Watch JARVIS respond** with voice and text

### Example Commands

- "Research the latest AI trends"
- "Write a Python function to sort a list"
- "Analyze this data" (uploads file)
- "Create a blog post about space exploration"
- "Schedule a meeting for tomorrow"

## 🏗️ Architecture

```
Frontend (React)
    ↓ WebSocket/HTTP
Backend (FastAPI)
    ↓
Master Orchestrator
    ↓
AI Agents (CrewAI)
    ↓
Tools (LangChain)
```

## 📚 Project Structure

```
jarvis-ai-system/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── orchestrator.py
│   │   ├── agents/
│   │   ├── services/
│   │   ├── models/
│   │   └── tools/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── context/
│   ├── package.json
│   └── Dockerfile
└── docker-compose.yml
```

## 🔧 Configuration

### Backend (.env)

```env
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
BRAVE_API_KEY=...
PORT=8000
DEBUG=True
```

### Frontend (.env)

```env
REACT_APP_API_URL=http://localhost:8000
```

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📊 Performance

- Intent Classification: <0.5s
- Simple Query: 1-3s
- Complex Analysis: 5-15s
- File Processing: 5-20s

## 🛠️ Troubleshooting

### Voice not working

- Use Chrome or Edge browser
- Enable microphone permissions
- Ensure HTTPS (required for Web Speech API)

### Backend errors

- Check API keys in .env
- Ensure Redis is running (if using)
- Check logs: `docker-compose logs backend`

### Frontend not connecting

- Verify REACT_APP_API_URL is correct
- Check CORS settings in backend
- Ensure backend is running

## 📖 API Documentation

Once running, visit:
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 License

MIT License - see LICENSE file

## 🙏 Acknowledgments

- OpenAI for GPT models
- Anthropic for Claude
- CrewAI for agent framework
- Three.js for 3D graphics

## 📧 Support

- Issues: GitHub Issues
- Email: support@jarvis-ai.com
- Discord: [Join Server]

## 🎯 Roadmap

- [ ] Mobile app (React Native)
- [ ] Multi-language support
- [ ] Voice cloning
- [ ] Smart home integration
- [ ] Plugin system
- [ ] Enterprise features

---

**Made with ❤️ by Your Team**

*Version 1.0.0*