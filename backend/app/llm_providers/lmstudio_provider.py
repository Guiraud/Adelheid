"""
LM Studio provider implementation
"""
import json
from typing import Dict, Any
import httpx
from .base import BaseLLMProvider


class LMStudioProvider(BaseLLMProvider):
    """LM Studio local models provider"""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.base_url = self.config.get("base_url", "http://localhost:1234/v1")
        self.model = self.config.get("model", "local-model")
        self.timeout = self.config.get("timeout", 120.0)

    def validate_config(self) -> None:
        """Validate LM Studio configuration"""
        # LM Studio doesn't need API key for local installation
        pass

    async def analyze(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3
    ) -> str:
        """Analyze using LM Studio local models"""
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            # LM Studio uses OpenAI-compatible API
            url = f"{self.base_url}/chat/completions"

            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": temperature,
                "max_tokens": 4096
            }

            # Add response format if supported
            if self.supports_json_mode:
                payload["response_format"] = {"type": "json_object"}

            response = await client.post(url, json=payload)
            response.raise_for_status()

            data = response.json()
            content = data.get("choices", [{}])[0].get("message", {}).get("content", "")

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
                raise ValueError("LM Studio did not return valid JSON")

    def get_provider_info(self) -> Dict[str, Any]:
        """Get LM Studio provider information"""
        return {
            "provider": self.name,
            "model": self.model,
            "base_url": self.base_url,
            "supports_json": self.supports_json_mode,
            "description": "LM Studio local models with OpenAI-compatible API"
        }

    @property
    def name(self) -> str:
        return "lmstudio"

    @property
    def supports_json_mode(self) -> bool:
        return False  # Depends on model, conservative default
