from fastapi import APIRouter, Depends, HTTPException, status
from typing import Union
from app.schemas import (
    QuestionGenerationRequest,
    MCQResponse,
    CodingResponse,
    QuestionTypeEnum,
)
from app.services.groq_service import GroqService

router = APIRouter()

def get_groq_service() -> GroqService:
    try:
        return GroqService()
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post(
    "/generate",
    response_model=Union[MCQResponse, CodingResponse],
    summary="Generate questions based on topic, subtopic, difficulty, and type",
    status_code=status.HTTP_200_OK
)
async def generate_questions(
    request: QuestionGenerationRequest,
    groq_service: GroqService = Depends(get_groq_service)
) -> Union[MCQResponse, CodingResponse]:
    """
    Generate questions using the Groq API.
    - **topic**: Main subject (cannot be empty)
    - **subtopic**: Specific subtopic (cannot be empty)
    - **difficulty**: Easy, Medium, or Hard
    - **question_type**: MCQ or Coding
    - **number_of_questions**: Number of questions to generate (1 to 50)
    """
    try:
        if request.question_type == QuestionTypeEnum.MCQ:
            questions_data = await groq_service.generate_mcqs(
                topic=request.topic,
                subtopic=request.subtopic,
                difficulty=request.difficulty.value,
                number_of_questions=request.number_of_questions
            )
            return MCQResponse(**questions_data)
        
        elif request.question_type == QuestionTypeEnum.CODING:
            questions_data = await groq_service.generate_coding_questions(
                topic=request.topic,
                subtopic=request.subtopic,
                difficulty=request.difficulty.value,
                number_of_questions=request.number_of_questions
            )
            return CodingResponse(**questions_data)
        
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Unsupported question type."
            )
            
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Failed to generate structured questions: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Groq API service failure: {str(e)}"
        )
