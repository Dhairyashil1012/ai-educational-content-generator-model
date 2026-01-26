from pydantic import BaseModel
from typing import List

class MCQ(BaseModel):
    question: str
    options: List[str]
    answer: str

class GeneratorInput(BaseModel):
    grade: int
    topic: str
    feedback: List[str] = []

class GeneratorOutput(BaseModel):
    explanation: str
    mcqs: List[MCQ]

class ReviewerOutput(BaseModel):
    status: str  # "pass" or "fail"
    feedback: List[str]
