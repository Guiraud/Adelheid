"""
Adelheid - Fallacy Detection API
Main FastAPI application
"""
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os

from app.analysis_service import AnalysisService
from app.llm_providers import get_available_providers
from app.cache import AnalysisCache
from app.rate_limiter import RateLimiter

app = FastAPI(
    title="Adelheid API",
    description="Detect fallacies, manipulative rhetoric, and cognitive biases in political discourse",
    version="2.0.0"
)

# CORS middleware for frontend communication
ALLOWED_ORIGINS = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:3000,http://localhost:5173,https://adelheid.newsforge.app"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
analysis_service = AnalysisService()
cache = AnalysisCache(cache_dir=os.getenv("CACHE_DIR", "cache"), ttl_hours=24)
rate_limiter = RateLimiter(
    requests_per_minute=int(os.getenv("RATE_LIMIT_PER_MINUTE", "10")),
    requests_per_hour=int(os.getenv("RATE_LIMIT_PER_HOUR", "100"))
)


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
    cached: Optional[bool] = False


@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "name": "Adelheid API",
        "version": "2.0.0",
        "status": "running",
        "description": "Fallacy and bias detection in political discourse",
        "documentation": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "cache_stats": cache.get_stats()
    }


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_text(request: AnalysisRequest, http_request: Request):
    """
    Analyze text for fallacies, biases, and persuasive strategies

    Args:
        request: Analysis request containing text and optional language
        http_request: HTTP request object for rate limiting

    Returns:
        Detailed analysis with detected fallacies, biases, and strategies
    """
    # Get client info for rate limiting
    client_ip = http_request.client.host if http_request.client else "unknown"
    user_agent = http_request.headers.get("user-agent", "")

    # Check rate limit
    allowed, message, retry_after = rate_limiter.check_rate_limit(client_ip, user_agent)
    if not allowed:
        raise HTTPException(
            status_code=429,
            detail=message,
            headers={"Retry-After": str(retry_after)}
        )

    # Validate input
    if not request.text or len(request.text.strip()) < 10:
        raise HTTPException(
            status_code=400,
            detail="Text must be at least 10 characters long"
        )

    # Check if text is too long (prevent abuse)
    if len(request.text) > 50000:
        raise HTTPException(
            status_code=400,
            detail="Text is too long (max 50,000 characters)"
        )

    # Get provider
    provider = request.provider or analysis_service.provider_name

    # Check cache first
    cached_result = cache.get(request.text, request.language, provider)
    if cached_result:
        cached_result["cached"] = True
        return cached_result

    # Perform analysis
    try:
        result = await analysis_service.analyze(
            request.text,
            request.language,
            provider_override=request.provider
        )

        # Cache the result
        cache.set(request.text, result, request.language, provider)

        result["cached"] = False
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


@app.get("/rate-limit")
async def get_rate_limit(request: Request):
    """Get rate limit status for current client"""
    client_ip = request.client.host if request.client else "unknown"
    user_agent = request.headers.get("user-agent", "")

    remaining = rate_limiter.get_remaining(client_ip, user_agent)
    return remaining


@app.get("/examples")
async def get_examples():
    """Get example texts for analysis"""
    return {
        "examples": [
            {
                "title": "Discours manipulateur (Français)",
                "language": "fr",
                "text": "Tous les experts disent que cette politique est dangereuse. Si nous l'adoptons, c'est la fin de notre économie. Mon adversaire ne comprend rien - après tout, il n'a jamais dirigé d'entreprise. C'est simple : soit vous êtes avec nous, soit vous êtes contre la France."
            },
            {
                "title": "Manipulative Speech (English)",
                "language": "en",
                "text": "Everyone knows this policy will destroy our country. My opponent is clearly unqualified - they've never run a business. If we let them win, it's the beginning of the end. You're either with us or against progress."
            },
            {
                "title": "Débat politique avec sophismes",
                "language": "fr",
                "text": "Cette réforme est nécessaire car tout le monde la soutient. Les sondages montrent que 51% des gens sont pour, donc c'est forcément la bonne décision. Ceux qui s'y opposent sont soit mal informés, soit ont des intérêts cachés."
            }
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
