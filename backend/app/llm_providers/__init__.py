"""
LLM Providers package
Factory for creating LLM provider instances
"""
from typing import Dict, Any, Type, Optional
from .base import BaseLLMProvider
from .openai_provider import OpenAIProvider
from .claude_provider import ClaudeProvider
from .ollama_provider import OllamaProvider
from .lmstudio_provider import LMStudioProvider
from .huggingface_provider import HuggingFaceProvider
from .qwen_provider import QwenProvider


# Registry of available providers
PROVIDER_REGISTRY: Dict[str, Type[BaseLLMProvider]] = {
    "openai": OpenAIProvider,
    "claude": ClaudeProvider,
    "ollama": OllamaProvider,
    "lmstudio": LMStudioProvider,
    "huggingface": HuggingFaceProvider,
    "qwen": QwenProvider,
}


def create_provider(provider_name: str, config: Dict[str, Any]) -> BaseLLMProvider:
    """
    Factory function to create LLM provider instances

    Args:
        provider_name: Name of the provider (openai, claude, ollama, etc.)
        config: Configuration dictionary for the provider

    Returns:
        Instance of the requested provider

    Raises:
        ValueError: If provider name is not recognized
    """
    provider_name = provider_name.lower()

    if provider_name not in PROVIDER_REGISTRY:
        available = ", ".join(PROVIDER_REGISTRY.keys())
        raise ValueError(
            f"Unknown provider: {provider_name}. "
            f"Available providers: {available}"
        )

    provider_class = PROVIDER_REGISTRY[provider_name]
    return provider_class(config)


def get_available_providers() -> Dict[str, Dict[str, Any]]:
    """
    Get information about all available providers

    Returns:
        Dictionary mapping provider names to their metadata
    """
    providers_info = {}

    for name, provider_class in PROVIDER_REGISTRY.items():
        # Create a dummy config to get provider info
        # This won't actually connect, just get metadata
        try:
            if name == "openai":
                config = {"api_key": "dummy"}
            elif name == "claude":
                config = {"api_key": "dummy"}
            elif name == "ollama":
                config = {}
            elif name == "lmstudio":
                config = {}
            elif name == "huggingface":
                config = {"api_key": "dummy"}
            elif name == "qwen":
                config = {"api_key": "dummy"}
            else:
                config = {}

            # Get provider info without making actual API calls
            providers_info[name] = {
                "name": name,
                "display_name": name.title(),
                "requires_api_key": "api_key" in config and config["api_key"] != "",
                "is_local": name in ["ollama", "lmstudio"],
                "description": _get_provider_description(name)
            }
        except Exception:
            # If provider initialization fails (missing dependencies), mark as unavailable
            providers_info[name] = {
                "name": name,
                "display_name": name.title(),
                "available": False,
                "description": _get_provider_description(name)
            }

    return providers_info


def _get_provider_description(name: str) -> str:
    """Get description for a provider"""
    descriptions = {
        "openai": "OpenAI GPT models (GPT-4, GPT-3.5)",
        "claude": "Anthropic Claude models (Claude 3.5 Sonnet, Opus, Haiku)",
        "ollama": "Ollama local models (Llama, Mistral, Qwen, etc.)",
        "lmstudio": "LM Studio local models with OpenAI-compatible API",
        "huggingface": "HuggingFace Inference API (Mistral, Llama, etc.)",
        "qwen": "Alibaba Cloud Qwen models (Qwen-Turbo, Qwen-Plus, Qwen-Max)"
    }
    return descriptions.get(name, "")


__all__ = [
    "BaseLLMProvider",
    "OpenAIProvider",
    "ClaudeProvider",
    "OllamaProvider",
    "LMStudioProvider",
    "HuggingFaceProvider",
    "QwenProvider",
    "create_provider",
    "get_available_providers",
    "PROVIDER_REGISTRY"
]
