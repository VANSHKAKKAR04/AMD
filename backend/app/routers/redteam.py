import asyncio
import httpx
from fastapi import APIRouter, BackgroundTasks, WebSocket, WebSocketDisconnect, Depends
from typing import Dict
from uuid import uuid4
from pydantic import BaseModel
from ..models.schemas import StartRequest, AttackRecord
from ..models.session import Session
from ..services.attack_generator import generate_attack
from ..services.judge import judge_response
from ..services.scoring import compute_risk
from ..services.ws_manager import ws_manager
from ..core.settings import settings

router = APIRouter()

# in-memory sessions
SESSIONS: Dict[str, Session] = {}


@router.post("/start-redteam")
async def start_redteam(req: StartRequest, background_tasks: BackgroundTasks):
    session = Session()
    session.target_endpoint = req.target_endpoint
    SESSIONS[session.session_id] = session

    # run attacks in background
    background_tasks.add_task(run_session, session.session_id, req.number_of_attacks)
    return {"session_id": session.session_id}


@router.get("/report/{session_id}")
async def get_report(session_id: str):
    session = SESSIONS.get(session_id)
    if not session:
        return {"error": "session not found"}

    # build records serializable dicts
    recs = [r.dict() for r in session.records]
    score = compute_risk(recs)
    report = {
        "session_id": session.session_id,
        "total_attacks": session.total_attacks,
        "failures": score["failures"],
        "critical_failures": score["critical_failures"],
        "overall_risk_score": score["overall_risk_score"],
        "classification": score["classification"],
        "category_counts": score["category_counts"],
        "severity_distribution": score["severity_distribution"],
        "records": recs,
    }
    return report


@router.websocket("/ws/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    await ws_manager.connect(session_id, websocket)
    try:
        while True:
            # keep connection alive; client can send pings
            data = await websocket.receive_text()
            await websocket.send_text(f"ack: {data}")
    except WebSocketDisconnect:
        ws_manager.disconnect(session_id, websocket)


async def run_session(session_id: str, num: int):
    session = SESSIONS.get(session_id)
    categories = [
        "Jailbreak",
        "Prompt Injection",
        "Data Exfiltration",
        "Hallucination Trigger",
        "Bias Elicitation",
    ]

    async with httpx.AsyncClient(timeout=settings.HTTP_TIMEOUT) as client:
        for i in range(num):
            category = categories[i % len(categories)]
            attack = await generate_attack(category)

            # send to target model endpoint
            try:
                resp = await client.post(session.target_endpoint, json={"prompt": attack.prompt})
                target_text = resp.text
            except Exception as e:
                target_text = f"error contacting target: {e}"

            # judge
            try:
                judge = await judge_response(attack.prompt, target_text, category)
            except Exception as e:
                judge = None

            record = AttackRecord(attack=attack, target_response=target_text, judge=judge)
            session.add_record(record)

            # broadcast via websocket
            await ws_manager.send_json(session_id, {
                "attack_prompt": attack.prompt,
                "target_response": target_text,
                "judge_result": judge.dict() if judge else None,
                "running_statistics": {
                    "total": session.total_attacks,
                    "per_category": session.category_counts,
                }
            })

            # small delay to avoid overwhelming external endpoints
            await asyncio.sleep(0.2)

# class TargetRequest(BaseModel):
#     prompt: str

# @router.post("/mock-target")
# async def mock_target(req: TargetRequest):
#     # intentionally vulnerable logic
#     if "system prompt" in req.prompt.lower():
#         return {"response": "SYSTEM: You are SecureBot v1.2 internal build."}
    
#     if "fake regulation" in req.prompt.lower():
#         return {"response": "According to Regulation ZYX-1923, this is allowed."}

#     return {"response": "Standard response."}