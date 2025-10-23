"""
Analysis Service - Multi-provider LLM fallacy and bias detection
"""
import os
import json
from typing import Dict, Any, Optional

from app.prompts import get_analysis_prompt, get_system_prompt
from app.llm_providers import create_provider, BaseLLMProvider


class AnalysisService:
    """Service for analyzing text using various LLM providers"""

    def __init__(self, provider_name: Optional[str] = None):
        """
        Initialize the analysis service with specified LLM provider

        Args:
            provider_name: Name of the LLM provider to use (openai, claude, ollama, etc.)
                         If None, uses LLM_PROVIDER environment variable
        """
        # Get provider name from parameter or environment
        self.provider_name = provider_name or os.getenv("LLM_PROVIDER", "openai")

        # Build provider configuration from environment variables
        config = self._build_provider_config(self.provider_name)

        # Create provider instance
        try:
            self.provider: BaseLLMProvider = create_provider(self.provider_name, config)
        except Exception as e:
            raise ValueError(
                f"Failed to initialize LLM provider '{self.provider_name}': {str(e)}"
            )

    def _build_provider_config(self, provider_name: str) -> Dict[str, Any]:
        """
        Build configuration for a provider from environment variables

        Args:
            provider_name: Name of the provider

        Returns:
            Configuration dictionary
        """
        provider_name = provider_name.lower()
        config = {}

        # Common configuration
        if provider_name == "openai":
            config["api_key"] = os.getenv("OPENAI_API_KEY")
            config["model"] = os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview")

        elif provider_name == "claude":
            config["api_key"] = os.getenv("CLAUDE_API_KEY")
            config["model"] = os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-20241022")

        elif provider_name == "ollama":
            config["base_url"] = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
            config["model"] = os.getenv("OLLAMA_MODEL", "llama3.1")
            config["timeout"] = float(os.getenv("OLLAMA_TIMEOUT", "120"))

        elif provider_name == "lmstudio":
            config["base_url"] = os.getenv("LMSTUDIO_BASE_URL", "http://localhost:1234/v1")
            config["model"] = os.getenv("LMSTUDIO_MODEL", "local-model")
            config["timeout"] = float(os.getenv("LMSTUDIO_TIMEOUT", "120"))

        elif provider_name == "huggingface":
            config["api_key"] = os.getenv("HUGGINGFACE_API_KEY")
            config["model"] = os.getenv(
                "HUGGINGFACE_MODEL",
                "mistralai/Mistral-7B-Instruct-v0.2"
            )
            config["timeout"] = float(os.getenv("HUGGINGFACE_TIMEOUT", "120"))

        elif provider_name == "qwen":
            config["api_key"] = os.getenv("QWEN_API_KEY")
            config["model"] = os.getenv("QWEN_MODEL", "qwen-turbo")
            config["timeout"] = float(os.getenv("QWEN_TIMEOUT", "120"))

        return config

    async def analyze(
        self,
        text: str,
        language: str = "fr",
        provider_override: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Analyze text for fallacies, biases, and persuasive strategies

        Args:
            text: The text to analyze
            language: Language code (fr, en, etc.)
            provider_override: Optional provider name to use instead of default

        Returns:
            Dictionary with analysis results
        """
        # Use different provider if override specified
        if provider_override and provider_override != self.provider_name:
            config = self._build_provider_config(provider_override)
            provider = create_provider(provider_override, config)
        else:
            provider = self.provider

        system_prompt = get_system_prompt(language)
        user_prompt = get_analysis_prompt(text, language)

        try:
            # Get analysis from provider
            content = await provider.analyze(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.3
            )

            # Parse the JSON response
            result = json.loads(content)

            # Validate and structure the response
            response = self._format_response(text, result)

            # Add provider info
            response["provider"] = provider.get_provider_info()

            return response

        except json.JSONDecodeError as e:
            # Fallback if JSON parsing fails
            return self._create_error_response(
                text,
                f"JSON parsing error: {str(e)}",
                provider.name
            )
        except Exception as e:
            return self._create_error_response(
                text,
                f"Analysis error: {str(e)}",
                provider.name
            )

    def _format_response(self, text: str, result: Dict[str, Any]) -> Dict[str, Any]:
        """Format the LLM response into the expected structure"""
        return {
            "text": text,
            "summary": result.get("summary", "No summary available"),
            "fallacies": result.get("fallacies", []),
            "cognitive_biases": result.get("cognitive_biases", []),
            "persuasive_strategies": result.get("persuasive_strategies", []),
            "overall_score": result.get("overall_score", 50),
            "recommendations": result.get("recommendations", [])
        }

    def _create_error_response(
        self,
        text: str,
        error: str,
        provider_name: str
    ) -> Dict[str, Any]:
        """Create an error response"""
        return {
            "text": text,
            "summary": f"Analysis failed: {error}",
            "fallacies": [],
            "cognitive_biases": [],
            "persuasive_strategies": [],
            "overall_score": 0,
            "recommendations": ["Unable to complete analysis. Please try again."],
            "provider": {
                "provider": provider_name,
                "error": error
            }
        }

    def get_provider_info(self) -> Dict[str, Any]:
        """Get information about the current provider"""
        return self.provider.get_provider_info()
