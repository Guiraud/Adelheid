# Adelheid Backend

FastAPI backend for fallacy and bias detection in political discourse.

Supports multiple LLM providers: OpenAI, Claude, Ollama, LM Studio, HuggingFace, and Qwen.

**📖 [LLM Providers Guide](LLM_PROVIDERS.md)** - Complete guide for all supported providers

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env and configure your LLM provider (OpenAI, Claude, Ollama, etc.)
# See LLM_PROVIDERS.md for detailed setup instructions
```

4. Run the server:
```bash
cd ..
python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

- `GET /` - API information
- `GET /health` - Health check
- `GET /providers` - List available LLM providers
- `POST /analyze` - Analyze text for fallacies and biases (supports optional `provider` parameter)
- `GET /fallacies` - List of detectable fallacy types

## Testing

```bash
pytest
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
