
from fastapi import APIRouter
from pydantic import BaseModel
# from agents.langchain_agent import ask_agent
from agents.graph import app


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

class ChatRequest(BaseModel):
    question: str

@router.post("/")
def chat(request: ChatRequest):
    # answer = ask_agent(request.question)
    state = app.invoke(
        {
            "question": request.question
        },
        config={
        "configurable":{
            "thread_id":"demo"
        }
    }
)

    return {
        # "answer": answer
        "answer": state["answer"]
    }