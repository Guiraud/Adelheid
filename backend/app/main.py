"""
Adelheid - Fallacy Detection API
Main FastAPI application
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os

from app.analysis_service import AnalysisService
from app.llm_providers import get_available_providers

app = FastAPI(
    title="Adelheid API",
    description="Detect fallacies, manipulative rhetoric, and cognitive biases in political discourse",
    version="1.0.0"
)

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize analysis service
analysis_service = AnalysisService()


class AnalysisRequest(BaseModel):
    text: str
    language: Optional[str] = "fr"
    provider: Optional[str] = None  # Optional LLM provider override


class Fallacy(BaseModel):
    type: str
    description: str
    excerpt: str
    severity: str
    explanation: str


class CognitiveBias(BaseModel):
    type: str
    description: str
    excerpt: str
    explanation: str


class PersuasiveStrategy(BaseModel):
    type: str
    description: str
    excerpt: str
    explanation: str


class AnalysisResponse(BaseModel):
    text: str
    summary: str
    fallacies: List[Fallacy]
    cognitive_biases: List[CognitiveBias]
    persuasive_strategies: List[PersuasiveStrategy]
    overall_score: int
    recommendations: List[str]


@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "name": "Adelheid API",
        "version": "1.0.0",
        "status": "running",
        "description": "Fallacy and bias detection in political discourse"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_text(request: AnalysisRequest):
    """
    Analyze text for fallacies, biases, and persuasive strategies

    Args:
        request: Analysis request containing text and optional language

    Returns:
        Detailed analysis with detected fallacies, biases, and strategies
    """
    if not request.text or len(request.text.strip()) < 10:
        raise HTTPException(
            status_code=400,
            detail="Text must be at least 10 characters long"
        )

    try:
        result = await analysis_service.analyze(
            request.text,
            request.language,
            provider_override=request.provider
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


@app.get("/providers")
async def get_llm_providers():
    """Get list of available LLM providers"""
    providers = get_available_providers()
    current_provider = os.getenv("LLM_PROVIDER", "openai")

    return {
        "providers": providers,
        "current": current_provider,
        "description": "Available LLM providers for fallacy detection"
    }


@app.get("/fallacies")
async def get_fallacy_types():
    """Get list of detectable fallacy types"""
    return {
        "fallacies": [
            {"type": "ad_hominem", "name": "Ad Hominem", "description": "Attacking the person rather than the argument"},
            {"type": "strawman", "name": "Strawman", "description": "Misrepresenting an argument to make it easier to attack"},
            {"type": "slippery_slope", "name": "Slippery Slope", "description": "Asserting a chain of events without justification"},
            {"type": "false_dilemma", "name": "False Dilemma", "description": "Presenting only two options when more exist"},
            {"type": "appeal_to_authority", "name": "Appeal to Authority", "description": "Using authority as evidence instead of logic"},
            {"type": "appeal_to_emotion", "name": "Appeal to Emotion", "description": "Manipulating emotions instead of using valid reasoning"},
            {"type": "bandwagon", "name": "Bandwagon", "description": "Appealing to popularity as validation"},
            {"type": "hasty_generalization", "name": "Hasty Generalization", "description": "Drawing conclusions from insufficient evidence"},
            {"type": "red_herring", "name": "Red Herring", "description": "Introducing irrelevant information to divert attention"},
            {"type": "circular_reasoning", "name": "Circular Reasoning", "description": "Using the conclusion as a premise"}
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
