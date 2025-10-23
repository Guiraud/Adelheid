"""
Qwen (Alibaba Cloud) provider implementation
"""
import json
from typing import Dict, Any
import httpx
from .base import BaseLLMProvider


class QwenProvider(BaseLLMProvider):
    """Qwen (Alibaba Cloud) models provider"""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.api_key = self.config["api_key"]
        self.model = self.config.get("model", "qwen-turbo")
        self.base_url = self.config.get(
            "base_url",
            "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
        )
        self.timeout = self.config.get("timeout", 120.0)

    def validate_config(self) -> None:
        """Validate Qwen configuration"""
        if "api_key" not in self.config:
            raise ValueError("Qwen (Alibaba Cloud) API key is required")

    async def analyze(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3
    ) -> str:
        """Analyze using Qwen models"""
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            payload = {
                "model": self.model,
                "input": {
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ]
                },
                "parameters": {
                    "temperature": temperature,
                    "result_format": "message"
                }
            }

            response = await client.post(
                self.base_url,
                headers=headers,
                json=payload
            )
            response.raise_for_status()

            data = response.json()

            # Extract content from Qwen response format
            content = (
                data.get("output", {})
                .get("choices", [{}])[0]
                .get("message", {})
                .get("content", "")
            )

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
                # Try to find JSON object in text
                if "{" in content and "}" in content:
                    start = content.find("{")
                    end = content.rfind("}") + 1
                    potential_json = content[start:end]
                    try:
                        json.loads(potential_json)
                        return potential_json
                    except:
                        pass
                raise ValueError("Qwen did not return valid JSON")

    def get_provider_info(self) -> Dict[str, Any]:
        """Get Qwen provider information"""
        return {
            "provider": self.name,
            "model": self.model,
            "supports_json": self.supports_json_mode,
            "description": "Alibaba Cloud Qwen models (Qwen-Turbo, Qwen-Plus, Qwen-Max)"
        }

    @property
    def name(self) -> str:
        return "qwen"

    @property
    def supports_json_mode(self) -> bool:
        return False  # No strict JSON mode, but can generate JSON
