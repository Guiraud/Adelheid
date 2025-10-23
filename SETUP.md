# Adelheid MVP Phase 1 - Setup Guide

This guide will help you set up and run the Adelheid MVP locally.

## Prerequisites

- Python 3.9+ (for backend)
- Node.js 18+ (for frontend)
- **Choose one LLM provider:**
  - OpenAI API key ([get one here](https://platform.openai.com/api-keys))
  - Claude API key ([get one here](https://console.anthropic.com/))
  - Ollama installed locally ([download here](https://ollama.ai/))
  - LM Studio installed locally ([download here](https://lmstudio.ai/))
  - HuggingFace API key ([get one here](https://huggingface.co/settings/tokens))
  - Qwen/Alibaba Cloud API key ([get one here](https://dashscope.aliyun.com/))

**📖 For detailed provider setup, see [LLM Providers Guide](backend/LLM_PROVIDERS.md)**

## Quick Start

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your OpenAI API key
```

Edit the `.env` file to configure your chosen LLM provider:

**Option 1: OpenAI (Default)**
```
LLM_PROVIDER=openai
OPENAI_API_KEY=your_actual_api_key_here
OPENAI_MODEL=gpt-4-turbo-preview
```

**Option 2: Claude**
```
LLM_PROVIDER=claude
CLAUDE_API_KEY=your_claude_api_key_here
CLAUDE_MODEL=claude-3-5-sonnet-20241022
```

**Option 3: Ollama (Local - Free!)**
```
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
```

**Option 4: LM Studio (Local - Free!)**
```
LLM_PROVIDER=lmstudio
LMSTUDIO_BASE_URL=http://localhost:1234/v1
LMSTUDIO_MODEL=local-model
```

See [LLM Providers Guide](backend/LLM_PROVIDERS.md) for HuggingFace and Qwen setup.

### 2. Frontend Setup

```bash
# In a new terminal, navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Configure environment (optional)
cp .env.example .env
```

### 3. Running the Application

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at http://localhost:8000
API documentation at http://localhost:8000/docs

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

The web application will be available at http://localhost:3000

## Usage

1. Open http://localhost:3000 in your browser
2. Paste or type political discourse text in the text area
3. Select the language (French or English)
4. Click "Analyser" to run the analysis
5. View the results:
   - Overall argumentative quality score (0-100)
   - Detected fallacies with severity levels
   - Cognitive biases
   - Persuasive strategies
   - Recommendations for improvement

## API Endpoints

- `GET /` - API information
- `GET /health` - Health check
- `POST /analyze` - Analyze text
  ```json
  {
    "text": "Your text to analyze",
    "language": "fr"
  }
  ```
- `GET /fallacies` - List of detectable fallacy types

## Testing

### Backend Tests
```bash
cd backend
pytest
```

### Manual Testing
Try analyzing this sample text (in French):

```
"Tous les experts disent que cette politique est dangereuse. Si nous adoptons
cette mesure, c'est la fin de notre économie. Mon adversaire politique ne
comprend rien à l'économie - après tout, il n'a jamais dirigé d'entreprise.
C'est un choix simple : soit vous êtes avec nous, soit vous êtes contre la France."
```

Expected detections:
- Appeal to authority ("Tous les experts disent")
- Slippery slope ("c'est la fin de notre économie")
- Ad hominem ("il n'a jamais dirigé d'entreprise")
- False dilemma ("soit... soit...")

## Troubleshooting

### Backend won't start
- Check that Python 3.9+ is installed: `python --version`
- Verify virtual environment is activated
- Ensure OpenAI API key is set in `.env`
- Check port 8000 is not in use

### Frontend won't start
- Check Node.js version: `node --version` (should be 18+)
- Delete `node_modules` and run `npm install` again
- Check port 3000 is not in use

### Analysis fails
- Verify backend is running at http://localhost:8000/health
- Check OpenAI API key is valid and has credits
- Check browser console for errors
- Verify text is at least 10 characters long

### CORS errors
- Ensure backend CORS middleware allows the frontend origin
- Check that frontend is running on port 3000

## Cost Considerations

The application uses OpenAI GPT-4 Turbo API. Approximate costs:
- Short text (500 words): ~$0.02-0.05
- Medium text (1500 words): ~$0.05-0.10
- Long text (3000+ words): ~$0.10-0.20

Monitor your usage at https://platform.openai.com/usage

## Next Steps

- Add unit tests
- Implement caching to reduce API costs
- Add user authentication
- Create database for storing analyses
- Add export functionality (PDF, JSON)
- Implement batch processing

## Support

For issues and questions:
- GitHub Issues: [Create an issue](https://github.com/Guiraud/Adelheid/issues)
- Contact: mehdi.guiraud@gmail.com
