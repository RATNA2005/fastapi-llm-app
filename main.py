from fastapi import FastAPI
from pydantic import BaseModel

from llm_client import generate_response
from prompt import (
    summarize_prompt,
    translate_prompt,
    rewrite_prompt
)

app = FastAPI()

class Summarize(BaseModel):
    text: str

class Translate(BaseModel):
    text: str
    language: str

class Rewrite(BaseModel):
    text: str
    tone: str

@app.get("/")
async def root():
    return {"message": "Hello! Welcome"}


@app.post("/summarize")
async def summarize(request: Summarize):
    try:
        prompt = summarize_prompt(request.text)
        result = generate_response(prompt)
        return {"summary": result}
    except Exception as e:
        return {"error": str(e)}


@app.post("/translate")
async def translate(request: Translate):
    try:
        prompt = translate_prompt(request.text, request.language)
        result = generate_response(prompt)
        return {"translation": result}
    except Exception as e:
        return {"error": str(e)}


@app.post("/rewrite")
async def rewrite(request: Rewrite):
    try:
        prompt = rewrite_prompt(request.text, request.tone)
        result = generate_response(prompt)
        return {"rewrite": result}
    except Exception as e:
        return {"error": str(e)}