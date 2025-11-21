"""
Custom LLM configuration for OpenRouter
"""
from crewai import LLM
import os

def get_openrouter_llm():
    """Create LLM instance configured for OpenRouter"""
    return LLM(
        model=os.getenv('OPENAI_MODEL_NAME', 'google/gemma-2-9b-it:free'),
        base_url=os.getenv('OPENAI_API_BASE', 'https://openrouter.ai/api/v1'),
        api_key=os.getenv('OPENAI_API_KEY', '')
    )
