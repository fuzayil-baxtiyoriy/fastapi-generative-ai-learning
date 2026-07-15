import os
from fastapi import FastAPI, Body, Depends, Request
from openai import OpenAI
from dotenv import load_dotenv
from dependencies import get_urls_content
from schemas import TextModelRequest, TextModelResponse

load_dotenv()

app = FastAPI()

OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1")
OLLAMA_API_KEY = os.environ.get("OLLAMA_API_KEY", "ollama")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")

sync_client = OpenAI(
    base_url=OLLAMA_BASE_URL,
    api_key=OLLAMA_API_KEY
)

models = {"text": OLLAMA_MODEL}


def generate_text(model: str, prompt: str, temperature: float = 1.0) -> str:
    completion = sync_client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model=model,
        temperature=temperature,
    )
    return completion.choices[0].message.content


@app.post("/generate/text", response_model_exclude_defaults=True)
async def serve_text_to_text_controller(
    request: Request,
    body: TextModelRequest = Body(...),
    urls_content: str = Depends(get_urls_content)
) -> TextModelResponse:
    prompt = body.prompt + " " + urls_content
    output = generate_text(models["text"], prompt, body.temperature)
    return TextModelResponse(content=output, ip=request.client.host)
