from typing import Dict, List
from uuid import uuid4
from dataclasses import dataclass, field
from .schemas import AttackRecord


@dataclass
class Session:
    session_id: str = field(default_factory=lambda: str(uuid4()))
    target_endpoint: str = ""
    total_attacks: int = 0
    records: List[AttackRecord] = field(default_factory=list)
    category_counts: Dict[str, int] = field(default_factory=dict)

    def add_record(self, rec: AttackRecord):
        self.records.append(rec)
        self.total_attacks += 1
        cat = rec.attack.category
        self.category_counts[cat] = self.category_counts.get(cat, 0) + 1
