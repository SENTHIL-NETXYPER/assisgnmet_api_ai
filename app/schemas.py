from enum import Enum
from typing import List, Any
from pydantic import BaseModel, Field, field_validator

class DifficultyEnum(str, Enum):
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"

class QuestionTypeEnum(str, Enum):
    MCQ = "MCQ"
    CODING = "Coding"

class QuestionGenerationRequest(BaseModel):
    topic: str = Field(..., description="The main topic of the questions (e.g. Python, Java, SQL)")
    subtopic: str = Field(..., description="The subtopic or specific concept (e.g. Functions, Loops, Inheritance)")
    difficulty: DifficultyEnum = Field(..., description="Difficulty level")
    question_type: QuestionTypeEnum = Field(..., description="Type of questions to generate")
    number_of_questions: int = Field(..., description="Number of questions to generate (1 to 50)", ge=1, le=50)

    @field_validator("difficulty", mode="before")
    @classmethod
    def case_insensitive_difficulty(cls, v: Any) -> Any:
        if isinstance(v, str):
            val_lower = v.lower()
            for item in DifficultyEnum:
                if item.value.lower() == val_lower:
                    return item
        return v

    @field_validator("question_type", mode="before")
    @classmethod
    def case_insensitive_question_type(cls, v: Any) -> Any:
        if isinstance(v, str):
            val_lower = v.lower()
            for item in QuestionTypeEnum:
                if item.value.lower() == val_lower:
                    return item
        return v

    @field_validator("topic", "subtopic")
    @classmethod
    def cannot_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Field cannot be empty or only whitespace")
        return v.strip()

# MCQ output schema
class MCQQuestion(BaseModel):
    question: str
    options: List[str] = Field(..., min_length=4, max_length=4, description="List of exactly 4 options")
    answer: str = Field(..., description="The correct option/answer")
    explanation: str = Field(..., description="Brief explanation of why the answer is correct")

class MCQResponse(BaseModel):
    questions: List[MCQQuestion]

# Coding question test case schema
class CodingTestCase(BaseModel):
    input: str
    output: str

# Coding question output schema
class CodingQuestion(BaseModel):
    title: str
    problem: str
    difficulty: str
    constraints: str
    sample_input: str
    sample_output: str
    test_cases: List[CodingTestCase]
    time_complexity: str
    space_complexity: str
    tags: List[str]

class CodingResponse(BaseModel):
    questions: List[CodingQuestion]
