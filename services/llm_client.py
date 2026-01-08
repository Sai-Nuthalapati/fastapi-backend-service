import httpx
from fastapi import HTTPException
from core.config import settings

async def summarize_text(text: str) -> str:
    if not settings.OPENAI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="LLM API key not configured"
        )

    headers = {
        "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "Summarize the following text."},
            {"role": "user", "content": text},
        ],
        "temperature": 0.3,
    }

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.post(
                settings.OPENAI_API_URL,
                headers=headers,
                json=payload,
            )
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="LLM service unreachable")

    if response.status_code != 200:
        raise HTTPException(status_code=502, detail="LLM service failed")

    data = response.json()
    return data["choices"][0]["message"]["content"]
