"""
Ollama provider implementation for local models
"""
import json
from typing import Dict, Any
import httpx
from .base import BaseLLMProvider


class OllamaProvider(BaseLLMProvider):
    """Ollama local models provider"""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.base_url = self.config.get("base_url", "http://localhost:11434")
        self.model = self.config.get("model", "llama3.1")
        self.timeout = self.config.get("timeout", 120.0)

    def validate_config(self) -> None:
        """Validate Ollama configuration"""
        # Ollama doesn't need API key for local installation
        pass

    async def analyze(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3
    ) -> str:
        """Analyze using Ollama local models"""
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            # Ollama API endpoint
            url = f"{self.base_url}/api/chat"

            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "stream": False,
                "options": {
                    "temperature": temperature
                },
                "format": "json"  # Request JSON format
            }

            response = await client.post(url, json=payload)
            response.raise_for_status()

            data = response.json()
            content = data.get("message", {}).get("content", "")

            # Validate JSON
            try:
                json.loads(content)
                return content
            except json.JSONDecodeError:
                # Try to extract JSON from response
                if "```json" in content:
                    start = content.find("```json") + 7
                    end = content.find("```", start)
                    return content[start:end].strip()
                raise ValueError("Ollama did not return valid JSON")

    def get_provider_info(self) -> Dict[str, Any]:
        """Get Ollama provider information"""
        return {
            "provider": self.name,
            "model": self.model,
            "base_url": self.base_url,
            "supports_json": self.supports_json_mode,
            "description": "Ollama local models (Llama, Mistral, Qwen, etc.)"
        }

    @property
    def name(self) -> str:
        return "ollama"

    @property
    def supports_json_mode(self) -> bool:
        return True
