from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass
class P2000Message:
    timestamp: datetime
    raw_timestamp: str
    capcodes: List[str]
    message_text: str
    priority: Optional[str] = None # A1, A2, P1, B2, etc.
    service: Optional[str] = None # Ambulance, Brandweer, Politie, KNRM, Trauma
    city: Optional[str] = None
    region: Optional[str] = None
    raw_line: str = ""

    def to_dict(self):
        return {
            "timestamp": self.timestamp.isoformat(),
            "raw_timestamp": self.raw_timestamp,
            "capcodes": self.capcodes,
            "message_text": self.message_text,
            "priority": self.priority,
            "service": self.service,
            "city": self.city,
            "region": self.region,
            "raw_line": self.raw_line
        }
