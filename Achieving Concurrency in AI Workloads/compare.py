import os
from fastapi import FastAPI, Body
from openai import OpenAI, AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# 1. Point to your local Ollama server running on port 11434
# Local Ollama hosts its OpenAI-compatible endpoint at /v1/
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1")

# 2. Ollama runs locally without authentication, but the OpenAI SDK
# requires a non-empty string for the API key to avoid throwing errors.
OLLAMA_API_KEY = os.environ.get("OLLAMA_API_KEY", "ollama")

# 3. Specify the local model you downloaded (e.g., "llama3.2" or "qwen2.5-coder:7b")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")

sync_client = OpenAI(
    base_url=OLLAMA_BASE_URL,
    api_key=OLLAMA_API_KEY
)

async_client = AsyncOpenAI(
    base_url=OLLAMA_BASE_URL,
    api_key=OLLAMA_API_KEY
)


@app.post("/sync")
def sync_generate_text(prompt: str = Body(...)):
    completion = sync_client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model=OLLAMA_MODEL,
    )
    return completion.choices[0].message.content


@app.post("/async")
async def async_generate_text(prompt: str = Body(...)):
    completion = await async_client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model=OLLAMA_MODEL,
    )
    return completion.choices[0].message.content