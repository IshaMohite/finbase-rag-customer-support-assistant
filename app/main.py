import logging, time
from contextlib import asynccontextmanager
from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from . import rag

logging.basicConfig(level=logging.INFO)
state = {}

@asynccontextmanager
async def lifespan(app):
    state["r"] = rag.Retriever()      # index is built once, at startup
    yield

app = FastAPI(title="FinBase Support Assistant", lifespan=lifespan)

class Turn(BaseModel):
    question: str = Field(max_length=500)
    answer: str = Field(max_length=4000)

class Ask(BaseModel):
    question: str = Field(min_length=2, max_length=500)
    history: list[Turn] = []

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.get("/health")
def health():
    return {"chunks": len(state["r"].chunks), "mode": rag.MODE}

@app.post("/api/chat")
def chat(body: Ask):
    start = time.time()
    try:
        result = rag.answer(state["r"], body.question, [t.model_dump() for t in body.history])
    except Exception:
        logging.exception("chat failed")
        raise HTTPException(503, "The assistant is unavailable. Please try again.")
    logging.info("grounded=%s seconds=%.2f", result["grounded"], time.time() - start)
    return result
