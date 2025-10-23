"""
HuggingFace Inference API provider implementation
"""
import json
from typing import Dict, Any
import httpx
from .base import BaseLLMProvider


class HuggingFaceProvider(BaseLLMProvider):
    """HuggingFace Inference API provider"""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.api_key = self.config["api_key"]
        self.model = self.config.get("model", "mistralai/Mistral-7B-Instruct-v0.2")
        self.base_url = self.config.get(
            "base_url",
            f"https://api-inference.huggingface.co/models/{self.model}"
        )
        self.timeout = self.config.get("timeout", 120.0)

    def validate_config(self) -> None:
        """Validate HuggingFace configuration"""
        if "api_key" not in self.config:
            raise ValueError("HuggingFace API key is required")

    async def analyze(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3
    ) -> str:
        """Analyze using HuggingFace Inference API"""
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            # Combine system and user prompts for HF models
            combined_prompt = f"{system_prompt}\n\n{user_prompt}\n\nRespond ONLY with valid JSON:"

            payload = {
                "inputs": combined_prompt,
                "parameters": {
                    "temperature": temperature,
                    "max_new_tokens": 4096,
                    "return_full_text": False
                }
            }

            response = await client.post(
                self.base_url,
                headers=headers,
                json=payload
            )
            response.raise_for_status()

            data = response.json()

            # HF API returns different formats depending on model
            if isinstance(data, list) and len(data) > 0:
                content = data[0].get("generated_text", "")
            elif isinstance(data, dict):
                content = data.get("generated_text", data.get("text", ""))
            else:
                content = str(data)

            # Extract JSON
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
                raise ValueError("HuggingFace did not return valid JSON")

    def get_provider_info(self) -> Dict[str, Any]:
        """Get HuggingFace provider information"""
        return {
            "provider": self.name,
            "model": self.model,
            "supports_json": self.supports_json_mode,
            "description": "HuggingFace Inference API (Mistral, Llama, etc.)"
        }

    @property
    def name(self) -> str:
        return "huggingface"

    @property
    def supports_json_mode(self) -> bool:
        return False  # No strict JSON mode
