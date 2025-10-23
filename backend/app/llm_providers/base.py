"""
Base abstract class for LLM providers
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional


class BaseLLMProvider(ABC):
    """Abstract base class for LLM providers"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the provider with configuration

        Args:
            config: Dictionary with provider-specific configuration
        """
        self.config = config
        self.validate_config()

    @abstractmethod
    def validate_config(self) -> None:
        """
        Validate the provider configuration
        Raises ValueError if configuration is invalid
        """
        pass

    @abstractmethod
    async def analyze(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3
    ) -> str:
        """
        Analyze text using the LLM provider

        Args:
            system_prompt: System message/instructions
            user_prompt: User message with text to analyze
            temperature: Temperature for generation (0.0 - 1.0)

        Returns:
            JSON string with analysis results
        """
        pass

    @abstractmethod
    def get_provider_info(self) -> Dict[str, Any]:
        """
        Get information about this provider

        Returns:
            Dictionary with provider name, model, and other info
        """
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """Provider name"""
        pass

    @property
    @abstractmethod
    def supports_json_mode(self) -> bool:
        """Whether this provider supports JSON mode"""
        pass
