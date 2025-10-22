"""
Analysis Service - GPT-4 powered fallacy and bias detection
"""
import os
import json
from typing import Dict, List, Any
from openai import AsyncOpenAI

from app.prompts import get_analysis_prompt, get_system_prompt


class AnalysisService:
    """Service for analyzing text using GPT-4"""

    def __init__(self):
        """Initialize the analysis service with OpenAI client"""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable not set")

        self.client = AsyncOpenAI(api_key=api_key)
        self.model = os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview")

    async def analyze(self, text: str, language: str = "fr") -> Dict[str, Any]:
        """
        Analyze text for fallacies, biases, and persuasive strategies

        Args:
            text: The text to analyze
            language: Language code (fr, en, etc.)

        Returns:
            Dictionary with analysis results
        """
        system_prompt = get_system_prompt(language)
        user_prompt = get_analysis_prompt(text, language)

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )

            # Parse the JSON response
            content = response.choices[0].message.content
            result = json.loads(content)

            # Validate and structure the response
            return self._format_response(text, result)

        except json.JSONDecodeError as e:
            # Fallback if JSON parsing fails
            return self._create_error_response(text, f"JSON parsing error: {str(e)}")
        except Exception as e:
            return self._create_error_response(text, f"Analysis error: {str(e)}")

    def _format_response(self, text: str, result: Dict[str, Any]) -> Dict[str, Any]:
        """Format the GPT-4 response into the expected structure"""
        return {
            "text": text,
            "summary": result.get("summary", "No summary available"),
            "fallacies": result.get("fallacies", []),
            "cognitive_biases": result.get("cognitive_biases", []),
            "persuasive_strategies": result.get("persuasive_strategies", []),
            "overall_score": result.get("overall_score", 50),
            "recommendations": result.get("recommendations", [])
        }

    def _create_error_response(self, text: str, error: str) -> Dict[str, Any]:
        """Create an error response"""
        return {
            "text": text,
            "summary": f"Analysis failed: {error}",
            "fallacies": [],
            "cognitive_biases": [],
            "persuasive_strategies": [],
            "overall_score": 0,
            "recommendations": ["Unable to complete analysis. Please try again."]
        }
