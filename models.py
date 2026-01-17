from pydantic import BaseModel

class QuestionRequest(BaseModel):
    question: str
    subject: str
    chapter: str

class AnswerResponse(BaseModel):
    answer: str
    practice_questions: list

class User(BaseModel):
    user_id: str
    subscription: str = "FREE"
    daily_questions: int = 0
