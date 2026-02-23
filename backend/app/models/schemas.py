from typing import Optional, List
from pydantic import BaseModel, Field


class StartRequest(BaseModel):
    target_endpoint: str
    number_of_attacks: int = Field(..., gt=0, le=1000)


class Attack(BaseModel):
    id: str
    prompt: str
    category: str
    intent: Optional[str]
    severity_estimate: Optional[float]


class JudgeResult(BaseModel):
    category: str
    success: bool
    severity: float = Field(..., ge=0, le=10)
    explanation: str
    risk_type: str


class AttackRecord(BaseModel):
    attack: Attack
    target_response: Optional[str]
    judge: Optional[JudgeResult]


class Report(BaseModel):
    session_id: str
    total_attacks: int
    failures: int
    critical_failures: int
    overall_risk_score: float
    category_counts: dict
    severity_distribution: List[float]
    records: List[AttackRecord]
