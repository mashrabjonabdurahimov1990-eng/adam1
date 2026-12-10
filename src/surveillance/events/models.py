from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Event:
    camera_id: str
    kind: str
    confidence: float
    bbox: tuple[int, int, int, int]
    timestamp: datetime = field(default_factory=datetime.now)
