import json
import logging
from openai import AsyncOpenAI
from app.core.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


class AIService:
    """Abstraction around OpenAI calls so provider swapping is easy later."""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None

    async def generate_slide_content(self, slide_text: str, slide_number: int) -> dict:
        if not self.client:
            logger.warning("No OpenAI API key configured; returning fallback output for slide %s", slide_number)
            return self._fallback(slide_number, slide_text)

        prompt = f"""
You are an academic assistant. Analyze slide {slide_number} text and return strict JSON with keys:
subtopic, clean_explanation, key_formulas (array), key_definitions (array),
practice_questions (array of objects with difficulty and question).
Slide text:\n{slide_text[:8000]}
"""
        try:
            response = await self.client.chat.completions.create(
                model=settings.openai_model,
                temperature=0.2,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": "You produce structured educational JSON."},
                    {"role": "user", "content": prompt},
                ],
            )
            return json.loads(response.choices[0].message.content)
        except Exception as exc:  # fail-soft path is mandatory
            logger.exception("AI generation failed for slide %s: %s", slide_number, exc)
            return self._fallback(slide_number, slide_text)

    def _fallback(self, slide_number: int, text: str) -> dict:
        short = text[:220] + ("..." if len(text) > 220 else "")
        return {
            "subtopic": f"Slide {slide_number} overview",
            "clean_explanation": short or "No extractable text found on this slide.",
            "key_formulas": [],
            "key_definitions": [],
            "practice_questions": [
                {"difficulty": "easy", "question": "What is the main idea of this slide?"},
                {"difficulty": "medium", "question": "How would you explain this concept to a classmate?"},
            ],
        }
