
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.assistant import answer_question


app = FastAPI(
    title="Procurement Insight Assistant",
    description="AI-powered supplier analysis and procurement insights.",
    version="1.0.0",
)


class AskRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        max_length=1000,
        description="Ask a question about supplier records."
    )


class AskResponse(BaseModel):
    answer: str
    sources: list[dict]
    metadata: dict


@app.get("/")
def home():
    return {
        "message": "Procurement Insight Assistant API is running!"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest):
    try:
        result = answer_question(request.question)
        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your question."
        )
