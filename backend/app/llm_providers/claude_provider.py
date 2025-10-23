"""
Claude (Anthropic) provider implementation
"""
import json
from typing import Dict, Any
try:
    from anthropic import AsyncAnthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False

from .base import BaseLLMProvider


class ClaudeProvider(BaseLLMProvider):
    """Anthropic Claude models provider"""

    def __init__(self, config: Dict[str, Any]):
        if not ANTHROPIC_AVAILABLE:
            raise ImportError("anthropic package not installed. Install with: pip install anthropic")
        super().__init__(config)
        self.client = AsyncAnthropic(api_key=self.config["api_key"])
        self.model = self.config.get("model", "claude-3-5-sonnet-20241022")

    def validate_config(self) -> None:
        """Validate Claude configuration"""
        if "api_key" not in self.config:
            raise ValueError("Anthropic API key is required")

    async def analyze(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3
    ) -> str:
        """Analyze using Claude models"""
        # Claude expects system as separate parameter
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            temperature=temperature,
            system=system_prompt,
            messages=[
                {"role": "user", "content": user_prompt}
            ]
        )

        # Extract text content
        content = response.content[0].text

        # Try to parse as JSON to validate
        try:
            json.loads(content)
            return content
        except json.JSONDecodeError:
            # If not valid JSON, try to extract JSON from markdown code blocks
            if "```json" in content:
                start = content.find("```json") + 7
                end = content.find("```", start)
                return content[start:end].strip()
            raise ValueError("Claude did not return valid JSON")

    def get_provider_info(self) -> Dict[str, Any]:
        """Get Claude provider information"""
        return {
            "provider": self.name,
            "model": self.model,
            "supports_json": self.supports_json_mode,
            "description": "Anthropic Claude models (Claude 3.5 Sonnet, Opus, Haiku)"
        }

    @property
    def name(self) -> str:
        return "claude"

    @property
    def supports_json_mode(self) -> bool:
        return False  # Claude doesn't have strict JSON mode, but can return JSON
