"""
OpenAI provider implementation
"""
import json
from typing import Dict, Any
from openai import AsyncOpenAI
from .base import BaseLLMProvider


class OpenAIProvider(BaseLLMProvider):
    """OpenAI GPT models provider"""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.client = AsyncOpenAI(api_key=self.config["api_key"])
        self.model = self.config.get("model", "gpt-4-turbo-preview")

    def validate_config(self) -> None:
        """Validate OpenAI configuration"""
        if "api_key" not in self.config:
            raise ValueError("OpenAI API key is required")

    async def analyze(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3
    ) -> str:
        """Analyze using OpenAI GPT models"""
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=temperature,
            response_format={"type": "json_object"}
        )
        return response.choices[0].message.content

    def get_provider_info(self) -> Dict[str, Any]:
        """Get OpenAI provider information"""
        return {
            "provider": self.name,
            "model": self.model,
            "supports_json": self.supports_json_mode,
            "description": "OpenAI GPT models (GPT-4, GPT-3.5)"
        }

    @property
    def name(self) -> str:
        return "openai"

    @property
    def supports_json_mode(self) -> bool:
        return True
