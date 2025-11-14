# 🧠 Adelheid — Detecting Fallacies in Political Speech

**Adelheid** is an open-source project that detects **fallacies, manipulative rhetoric, and cognitive biases** in political discourse — live and in real-time.  
It empowers citizens, journalists, and educators with an AI-powered lens to decode the rhetorical tactics that shape our democracies.

> _"Named after Adelheid Schopenhauer, a silent observer of her brother’s philosophical dominance — this project reclaims voice, logic, and critique."_  

---

## 🎯 What does Adelheid do?

Adelheid uses **LLM models** to detect:
- 🧱 Logical fallacies (e.g. ad hominem, slippery slope, strawman)
- 🎯 Persuasive strategies (framing, false dilemmas, appeals to authority)
- 🧠 Cognitive biases (anchoring, halo effect, conformity bias)
- 💬 Ideological drift and manipulation over time

**Supported LLM Providers:**
- ☁️ OpenAI (GPT-4, GPT-3.5)
- ☁️ Claude (Anthropic)
- 💻 Ollama (Local models)
- 💻 LM Studio (Local models)
- ☁️ HuggingFace Inference API
- ☁️ Qwen (Alibaba Cloud)

Adelheid works in four phases:

| Phase | Description |
|-------|-------------|
| **1** | 📄 Text input (MVP): paste speech/debate text for fallacy detection |
| **2** | 🎙️ Live audio: real-time analysis of radio/podcast debates |
| **3** | 📺 Live video: transcription + fallacy overlay during live shows |
| **4** | 🐦 Social media tracking: real-time analysis of political discourse on X (formerly Twitter) |

---

## 🧬 Theoretical Backbone

Adelheid is grounded in:
- Computational argumentation (Serena Villata)
- Behavioral psychology (Daniel Kahneman, Amos Tversky)
- Persuasion science (Robert Cialdini)
- Social conformity studies (Solomon Asch, Leon Festinger)
- Cognitive bias theory (Herbert Simon, halo effect)

---

## 🚀 Live Demo

**Production App**: [https://adelheid.newsforge.app](https://adelheid.newsforge.app)

Try it now - analyze political discourse in real-time!

---

## 🚧 Project Status

✅ **Phase 1 MVP - Production Ready!**

**Implemented Features:**
- ✅ Text-based fallacy detection
- ✅ Multi-provider LLM support (6 providers)
- ✅ React web application
- ✅ FastAPI backend with caching
- ✅ Rate limiting & abuse prevention
- ✅ Export results (JSON/TXT)
- ✅ Analysis history (localStorage)
- ✅ Docker deployment ready
- ✅ Production-grade security (CORS, HTTPS, etc.)
- ✅ Example texts for quick testing
- ✅ Multi-language support (FR/EN)

**Documentation:**
- **[📚 Setup Guide](SETUP.md)** - Local development in 5 minutes
- **[🚀 Deployment Guide](DEPLOYMENT.md)** - Production deployment
- **[🤖 LLM Providers Guide](backend/LLM_PROVIDERS.md)** - All 6 providers explained

**Next Phases:**
- Phase 2: Audio streaming with real-time transcript
- Phase 3: Video overlay support (OBS + desktop capture)
- Phase 4: Social media tracking (Twitter/X monitoring)

---

## 🤖 Tech Stack

**Backend:**
- Python 3.9+
- FastAPI for REST API
- Multi-provider LLM support (OpenAI, Claude, Ollama, LM Studio, HuggingFace, Qwen)
- Pydantic for data validation
- **[📖 LLM Providers Guide](backend/LLM_PROVIDERS.md)**

**Frontend:**
- React 18 with Vite
- Axios for API communication
- Modern CSS with responsive design
- LLM provider selection in UI

**Future phases:**
- Whisper API for audio transcription
- Optional: macOS + Android app builds for native streaming

---

## 🔓 License

MIT License.  
You are free to use, modify, and contribute. Please cite the project and avoid using it for misinformation or surveillance.

---

## 🧭 Roadmap

### ✅ Phase 1 - Text Analysis MVP (COMPLETED)
  - [x] Backend API with FastAPI
  - [x] LLM-powered analysis with 6 providers
  - [x] React web interface
  - [x] Multi-language support (FR/EN)
  - [x] Caching system to reduce costs
  - [x] Rate limiting for abuse prevention
  - [x] Export functionality (JSON, TXT)
  - [x] Analysis history (localStorage)
  - [x] Docker deployment configuration
  - [x] Production deployment (adelheid.newsforge.app)
  - [x] Example texts for quick testing
  - [x] Comprehensive documentation

### 📅 Phase 2 - Audio Analysis (Planned)
- [ ] Whisper API integration for transcription
- [ ] Real-time audio streaming analysis
- [ ] Radio/podcast fallacy detection
- [ ] Audio file upload support
- [ ] Timeline visualization of fallacies

### 📅 Phase 3 - Video Analysis (Planned)
- [ ] Live video transcription
- [ ] OBS overlay plugin
- [ ] Desktop capture support
- [ ] Real-time fallacy highlighting in videos
- [ ] YouTube/Twitch integration

### 📅 Phase 4 - Social Media Monitoring (Planned)
- [ ] Twitter/X monitoring bot
- [ ] Real-time political discourse tracking
- [ ] Trend analysis dashboard
- [ ] Politician fallacy profiles
- [ ] Public API for researchers

### 🔮 Future Enhancements
- [ ] User authentication & cloud history
- [ ] PDF export with visualizations
- [ ] Mobile apps (iOS/Android)
- [ ] Dataset of annotated fallacies
- [ ] Fine-tuned model for fallacy detection
- [ ] Browser extension
- [ ] Community voting on analyses
- [ ] Multi-user collaboration features

---

## 🤝 Contributing

I'm currently solo on this — but if you’re into argumentation theory, LLMs, civic tech, or journalism, feel free to open issues or contribute via pull requests.

Let’s make political discourse legible again.

---

## 💬 Contact

👤 **Mehdi Guiraud** 
🌐 [https://tech.mehdiguiraud.info](https://tech.mehdiguiraud.info)  
🐙 GitHub: [@Guiraud](https://github.com/Guiraud)
🐙 GitLab: [@Guiraud](https://gitlab.com/Guiraud)


---

> _"Democracy dies in rhetorical fog — let’s clear the air."_
