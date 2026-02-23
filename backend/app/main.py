from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from .routers.redteam import router as redteam_router
from .routers.mock_target import router as mock_target_router
from .core.settings import settings

app = FastAPI(title="RedSling AI - Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(redteam_router, prefix="/api")
app.include_router(mock_target_router)

@app.get("/health")
async def health():
    return {"status": "ok", "env": settings.env}
