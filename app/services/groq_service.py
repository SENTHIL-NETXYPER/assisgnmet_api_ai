from groq import AsyncGroq
from app.config import settings
from app.prompts import (
    MCQ_SYSTEM_PROMPT,
    MCQ_USER_PROMPT,
    CODING_SYSTEM_PROMPT,
    CODING_USER_PROMPT,
)
from app.utils.parser import parse_json_response
import logging

logger = logging.getLogger(__name__)

class GroqService:
    def __init__(self) -> None:
        if not settings.groq_api_key:
            raise ValueError("GROQ_API_KEY is not set in the environment or .env file.")
        
        self.client = AsyncGroq(api_key=settings.groq_api_key)
        self.model = settings.groq_model

    async def generate_mcqs(
        self, topic: str, subtopic: str, difficulty: str, number_of_questions: int
    ) -> dict:
        system_prompt = MCQ_SYSTEM_PROMPT.format(
            topic=topic,
            subtopic=subtopic,
            difficulty=difficulty,
            number_of_questions=number_of_questions,
        )
        user_prompt = MCQ_USER_PROMPT.format(
            topic=topic,
            subtopic=subtopic,
            difficulty=difficulty,
            number_of_questions=number_of_questions,
        )
        return await self._call_groq_api(system_prompt, user_prompt)

    async def generate_coding_questions(
        self, topic: str, subtopic: str, difficulty: str, number_of_questions: int
    ) -> dict:
        system_prompt = CODING_SYSTEM_PROMPT.format(
            topic=topic,
            subtopic=subtopic,
            difficulty=difficulty,
            number_of_questions=number_of_questions,
        )
        user_prompt = CODING_USER_PROMPT.format(
            topic=topic,
            subtopic=subtopic,
            difficulty=difficulty,
            number_of_questions=number_of_questions,
        )
        return await self._call_groq_api(system_prompt, user_prompt)

    async def _call_groq_api(self, system_prompt: str, user_prompt: str) -> dict:
        try:
            chat_completion = await self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                model=self.model,
                temperature=0.7,
                response_format={"type": "json_object"},
            )
            raw_response = chat_completion.choices[0].message.content
            if not raw_response:
                raise ValueError("Received empty response from Groq API.")
            
            return parse_json_response(raw_response)
        except Exception as e:
            logger.error(f"Error communicating with Groq API: {e}", exc_info=True)
            raise e
