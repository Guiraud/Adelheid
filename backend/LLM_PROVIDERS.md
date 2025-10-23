# LLM Providers Guide

Adelheid supports multiple LLM providers for fallacy detection. This allows you to use cloud APIs or local models based on your needs.

## Supported Providers

| Provider | Type | API Key Required | Local | Description |
|----------|------|------------------|-------|-------------|
| **OpenAI** | Cloud | ✅ Yes | ❌ No | GPT-4, GPT-3.5 Turbo models |
| **Claude** | Cloud | ✅ Yes | ❌ No | Anthropic Claude 3.5 Sonnet, Opus, Haiku |
| **Ollama** | Local | ❌ No | ✅ Yes | Run Llama, Mistral, Qwen locally |
| **LM Studio** | Local | ❌ No | ✅ Yes | Local models with OpenAI-compatible API |
| **HuggingFace** | Cloud | ✅ Yes | ❌ No | Inference API for various models |
| **Qwen** | Cloud | ✅ Yes | ❌ No | Alibaba Cloud Qwen models |

## Configuration

### 1. OpenAI (Default)

**Requirements:**
- OpenAI API key from https://platform.openai.com/api-keys

**Configuration:**
```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4-turbo-preview
```

**Recommended Models:**
- `gpt-4-turbo-preview` - Best quality
- `gpt-4` - High quality
- `gpt-3.5-turbo` - Fast and economical

---

### 2. Claude (Anthropic)

**Requirements:**
- Anthropic API key from https://console.anthropic.com/
- Install: `pip install anthropic`

**Configuration:**
```bash
LLM_PROVIDER=claude
CLAUDE_API_KEY=sk-ant-...
CLAUDE_MODEL=claude-3-5-sonnet-20241022
```

**Recommended Models:**
- `claude-3-5-sonnet-20241022` - Best balance
- `claude-3-opus-20240229` - Highest quality
- `claude-3-haiku-20240307` - Fast and economical

---

### 3. Ollama (Local)

**Requirements:**
- Install Ollama: https://ollama.ai/
- Download a model: `ollama pull llama3.1`

**Configuration:**
```bash
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
OLLAMA_TIMEOUT=120
```

**Recommended Models:**
```bash
ollama pull llama3.1        # Meta's Llama 3.1 (70B or 8B)
ollama pull mistral         # Mistral 7B
ollama pull qwen2.5         # Alibaba Qwen 2.5
ollama pull gemma2          # Google Gemma 2
```

**Advantages:**
- ✅ Completely free
- ✅ Privacy (data stays local)
- ✅ No API costs
- ✅ Works offline

**Note:** Requires significant computational resources. 8B models need ~8GB RAM, 70B models need ~40GB RAM.

---

### 4. LM Studio (Local)

**Requirements:**
- Download LM Studio: https://lmstudio.ai/
- Load a model in LM Studio
- Start the local server

**Configuration:**
```bash
LLM_PROVIDER=lmstudio
LMSTUDIO_BASE_URL=http://localhost:1234/v1
LMSTUDIO_MODEL=local-model
LMSTUDIO_TIMEOUT=120
```

**Advantages:**
- ✅ User-friendly GUI
- ✅ Easy model management
- ✅ OpenAI-compatible API
- ✅ Works offline

---

### 5. HuggingFace Inference API

**Requirements:**
- HuggingFace account and API key
- Get key from: https://huggingface.co/settings/tokens

**Configuration:**
```bash
LLM_PROVIDER=huggingface
HUGGINGFACE_API_KEY=hf_...
HUGGINGFACE_MODEL=mistralai/Mistral-7B-Instruct-v0.2
HUGGINGFACE_TIMEOUT=120
```

**Recommended Models:**
- `mistralai/Mistral-7B-Instruct-v0.2`
- `meta-llama/Llama-2-70b-chat-hf`
- `bigscience/bloom`

**Note:** Free tier has rate limits. May experience cold start delays.

---

### 6. Qwen (Alibaba Cloud)

**Requirements:**
- Alibaba Cloud account
- DashScope API key from: https://dashscope.aliyun.com/

**Configuration:**
```bash
LLM_PROVIDER=qwen
QWEN_API_KEY=sk-...
QWEN_MODEL=qwen-turbo
QWEN_TIMEOUT=120
```

**Available Models:**
- `qwen-turbo` - Fast and economical
- `qwen-plus` - Balanced
- `qwen-max` - Highest quality

---

## Switching Providers

### Method 1: Environment Variable

Change `LLM_PROVIDER` in `.env`:
```bash
LLM_PROVIDER=ollama  # or claude, openai, etc.
```

### Method 2: Frontend Selection

Users can select providers directly in the web interface from the dropdown menu.

### Method 3: API Request

Include `provider` in the API request:
```json
{
  "text": "Your text to analyze",
  "language": "fr",
  "provider": "ollama"
}
```

---

## Cost Comparison

| Provider | Cost per 1M tokens | Free Tier | Notes |
|----------|-------------------|-----------|--------|
| OpenAI GPT-4 | $30-60 | $5 credit | Premium quality |
| Claude | $15-75 | $5 credit | Excellent reasoning |
| Ollama | $0 | Unlimited | Requires local hardware |
| LM Studio | $0 | Unlimited | Requires local hardware |
| HuggingFace | $0-2 | Limited | Free tier available |
| Qwen | $2-8 | Trial credit | Competitive pricing |

---

## Performance Comparison

Based on fallacy detection quality:

1. **GPT-4 Turbo** ⭐⭐⭐⭐⭐ - Best overall
2. **Claude 3.5 Sonnet** ⭐⭐⭐⭐⭐ - Excellent reasoning
3. **Llama 3.1 70B** ⭐⭐⭐⭐☆ - Strong local option
4. **Qwen-Max** ⭐⭐⭐⭐☆ - Good quality
5. **Mistral 7B** ⭐⭐⭐☆☆ - Decent for small models
6. **GPT-3.5 Turbo** ⭐⭐⭐☆☆ - Fast but less accurate

---

## Troubleshooting

### Provider Not Available
```python
ValueError: Unknown provider: xyz
```
**Solution:** Check spelling and ensure provider is in supported list.

### API Key Invalid
```python
ValueError: API key is required
```
**Solution:** Verify API key in `.env` file is correct.

### Connection Refused (Local Providers)
```
ConnectionError: Cannot connect to localhost
```
**Solution:** Ensure Ollama/LM Studio is running:
```bash
# For Ollama
ollama serve

# For LM Studio
# Start server from LM Studio UI
```

### Timeout Errors
**Solution:** Increase timeout in `.env`:
```bash
OLLAMA_TIMEOUT=300  # 5 minutes
```

### JSON Parsing Errors
Some models don't strictly follow JSON format.
**Solution:** The system automatically tries to extract JSON from markdown code blocks.

---

## Best Practices

### For Production
- Use **OpenAI GPT-4** or **Claude 3.5** for best accuracy
- Set up API key rotation
- Monitor usage and costs

### For Development
- Use **Ollama** with Llama 3.1 for free local testing
- No API costs
- Fast iteration

### For Privacy-Sensitive Use
- Use **Ollama** or **LM Studio** for complete data privacy
- All processing stays on your machine
- No data sent to third parties

### For Batch Processing
- Use **OpenAI GPT-3.5** for speed and cost
- Use **Qwen** for international users
- Implement caching to reduce API calls

---

## Adding New Providers

Want to add a new provider? Follow these steps:

1. Create a new provider class in `backend/app/llm_providers/`
2. Inherit from `BaseLLMProvider`
3. Implement required methods
4. Register in `__init__.py`
5. Add configuration to `.env.example`
6. Update this documentation

Example structure:
```python
from .base import BaseLLMProvider

class MyProvider(BaseLLMProvider):
    def validate_config(self):
        # Validate config
        pass

    async def analyze(self, system_prompt, user_prompt, temperature):
        # Implement analysis
        pass
```

---

## Support

For issues with specific providers:
- **OpenAI**: https://platform.openai.com/docs
- **Claude**: https://docs.anthropic.com/
- **Ollama**: https://github.com/ollama/ollama
- **LM Studio**: https://lmstudio.ai/docs
- **HuggingFace**: https://huggingface.co/docs
- **Qwen**: https://help.aliyun.com/zh/dashscope/
