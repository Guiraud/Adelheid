# 🧠 Adelheid — Detecting Fallacies in Political Speech

**Adelheid** is an open-source project that detects **fallacies, manipulative rhetoric, and cognitive biases** in political discourse — live and in real-time.  
It empowers citizens, journalists, and educators with an AI-powered lens to decode the rhetorical tactics that shape our democracies.

> _"Named after Adelheid Schopenhauer, a silent observer of her brother’s philosophical dominance — this project reclaims voice, logic, and critique."_  

---

## 🎯 What does Adelheid do?

Adelheid uses **OpenAI models (GPT-4, Whisper)** to detect:
- 🧱 Logical fallacies (e.g. ad hominem, slippery slope, strawman)
- 🎯 Persuasive strategies (framing, false dilemmas, appeals to authority)
- 🧠 Cognitive biases (anchoring, halo effect, conformity bias)
- 💬 Ideological drift and manipulation over time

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

## 🚧 Project Status

✅ **Phase 1 MVP is now available!**
- Text-based fallacy detection implemented
- Web application with React frontend
- FastAPI backend with GPT-4 integration
- Real-time analysis of political discourse

**[📚 Installation Guide](SETUP.md)** - Get started in 5 minutes

Next up:
- Integration of Whisper API (Phase 2)
- Audio streaming with real-time transcript
- UX prototype for live stream annotation

---

## 🤖 Tech Stack

**Backend:**
- Python 3.9+
- FastAPI for REST API
- OpenAI GPT-4 Turbo for analysis
- Pydantic for data validation

**Frontend:**
- React 18 with Vite
- Axios for API communication
- Modern CSS with responsive design

**Future phases:**
- Whisper API for audio transcription
- Optional: macOS + Android app builds for native streaming

---

## 🔓 License

MIT License.  
You are free to use, modify, and contribute. Please cite the project and avoid using it for misinformation or surveillance.

---

## 🧭 Roadmap

- [x] **MVP with fallacy detection in text** (Phase 1 - Complete)
  - [x] Backend API with FastAPI
  - [x] GPT-4 powered analysis
  - [x] React web interface
  - [x] Multi-language support (FR/EN)
- [ ] Audio streaming with real-time transcript + annotation (Phase 2)
- [ ] Video overlay support (OBS + desktop capture) (Phase 3)
- [ ] X / Twitter monitoring bot + dashboard (Phase 4)
- [ ] Dataset of annotated fallacies for fine-tuning
- [ ] User authentication and history
- [ ] Export functionality (PDF, JSON)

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
