from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Depends, HTTPException
from models import QuestionRequest, AnswerResponse, User
from ai_engine import get_ai_answer
from auth import get_current_user

app = FastAPI(title="SmartExam AI")

@app.post("/ask", response_model=AnswerResponse)
def ask_question(req: QuestionRequest, user: User = Depends(get_current_user)):
    if user.subscription == "FREE" and user.daily_questions >= 5:
        raise HTTPException(status_code=403, detail="Daily limit reached")

    answer = get_ai_answer(req.question, req.subject, req.chapter)
    user.daily_questions += 1

    return {
        "answer": answer,
        "practice_questions": [
            "Explain the concept in your own words",
            "Solve a similar numerical problem",
            "Write two key formulas"
        ]
    }
