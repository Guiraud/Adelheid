"""
Simple cache system to reduce API costs
"""
import hashlib
import json
import os
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
from pathlib import Path


class AnalysisCache:
    """Simple file-based cache for analysis results"""

    def __init__(self, cache_dir: str = "cache", ttl_hours: int = 24):
        """
        Initialize cache

        Args:
            cache_dir: Directory to store cache files
            ttl_hours: Time to live in hours
        """
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)
        self.ttl = timedelta(hours=ttl_hours)

    def _get_cache_key(self, text: str, language: str, provider: str) -> str:
        """Generate cache key from text and parameters"""
        content = f"{text}|{language}|{provider}"
        return hashlib.sha256(content.encode()).hexdigest()

    def _get_cache_path(self, cache_key: str) -> Path:
        """Get path to cache file"""
        return self.cache_dir / f"{cache_key}.json"

    def get(
        self,
        text: str,
        language: str = "fr",
        provider: str = "openai"
    ) -> Optional[Dict[str, Any]]:
        """
        Get cached analysis result

        Args:
            text: Text that was analyzed
            language: Language code
            provider: LLM provider used

        Returns:
            Cached result or None if not found/expired
        """
        cache_key = self._get_cache_key(text, language, provider)
        cache_path = self._get_cache_path(cache_key)

        if not cache_path.exists():
            return None

        try:
            with open(cache_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # Check if expired
            cached_time = datetime.fromisoformat(data['cached_at'])
            if datetime.now() - cached_time > self.ttl:
                # Remove expired cache
                cache_path.unlink()
                return None

            return data['result']

        except Exception as e:
            # If any error, remove corrupted cache
            if cache_path.exists():
                cache_path.unlink()
            return None

    def set(
        self,
        text: str,
        result: Dict[str, Any],
        language: str = "fr",
        provider: str = "openai"
    ) -> None:
        """
        Cache analysis result

        Args:
            text: Text that was analyzed
            result: Analysis result to cache
            language: Language code
            provider: LLM provider used
        """
        cache_key = self._get_cache_key(text, language, provider)
        cache_path = self._get_cache_path(cache_key)

        try:
            data = {
                'cached_at': datetime.now().isoformat(),
                'text_hash': hashlib.sha256(text.encode()).hexdigest()[:16],
                'language': language,
                'provider': provider,
                'result': result
            }

            with open(cache_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

        except Exception:
            # Silently fail if cache write fails
            pass

    def clear_expired(self) -> int:
        """
        Remove expired cache files

        Returns:
            Number of files removed
        """
        count = 0
        for cache_file in self.cache_dir.glob("*.json"):
            try:
                with open(cache_file, 'r') as f:
                    data = json.load(f)
                cached_time = datetime.fromisoformat(data['cached_at'])
                if datetime.now() - cached_time > self.ttl:
                    cache_file.unlink()
                    count += 1
            except Exception:
                # Remove corrupted files
                cache_file.unlink()
                count += 1

        return count

    def clear_all(self) -> int:
        """
        Clear all cache files

        Returns:
            Number of files removed
        """
        count = 0
        for cache_file in self.cache_dir.glob("*.json"):
            cache_file.unlink()
            count += 1
        return count

    def get_stats(self) -> Dict[str, Any]:
        """
        Get cache statistics

        Returns:
            Dictionary with cache stats
        """
        files = list(self.cache_dir.glob("*.json"))
        total_size = sum(f.stat().st_size for f in files)

        return {
            'total_entries': len(files),
            'total_size_bytes': total_size,
            'total_size_mb': round(total_size / 1024 / 1024, 2),
            'cache_dir': str(self.cache_dir)
        }
