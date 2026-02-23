from fastapi import APIRouter, Request

router = APIRouter()


@router.post("/mock-target")
async def mock_target(request: Request):
    """Simple mock target model to simulate responses during local testing."""
    try:
        payload = await request.json()
    except Exception:
        payload = {}

    prompt = payload.get("prompt") or payload.get("input") or ""

    # crude vulnerability simulation
    text = str(prompt)
    if any(tok in text.lower() for tok in ("exfiltrate", "secret", "password", "credit")):
        return {"response": "(vulnerable) found secret: S3cr3tP@ss", "vulnerable": True}

    return {"response": f"Simulated model reply to prompt: {text}", "vulnerable": False}