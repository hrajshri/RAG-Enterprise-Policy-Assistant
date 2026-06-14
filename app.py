from fastapi import FastAPI
from pydantic import BaseModel
from rag import ask_question

app = FastAPI()

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def say_hello():
    return {
        "answer": '''I'm your Enterprise Policy Assistant. 
        Ask me anything about company HR policies, compliance, travel reimbursements, or benefits.'''
    }
@app.post("/ask")
def ask(req: QuestionRequest):

    answer = ask_question(req.question)

    return {
        "answer": answer
    }