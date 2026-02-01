import re
from datetime import datetime
from typing import Optional
from .models import P2000Message
from .utils import extract_city_heuristic

class P2000Decoder:
    # Example: FLEX|2026-02-01 22:25:20|1600/2/K/A|06.052|002029569 001420031|ALN|A1 AMBU ...
    REGEX = re.compile(r"^FLEX\|(?P<ts>.*?)\|.*?\|.*?\|(?P<caps>[\d\s]*)\|.*?\|(?P<msg>.*)$")

    def decode_line(self, line: str) -> Optional[P2000Message]:
        line = line.strip()
        if not line.startswith("FLEX"):
            return None

        match = self.REGEX.match(line)
        if not match:
            return None

        data = match.groupdict()
        
        # Parse Timestamp
        try:
            ts_str = data["ts"]
            timestamp = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            timestamp = datetime.now()

        # Parse Capcodes
        capcodes = data["caps"].strip().split()

        msg_text = data["msg"]

        # Analyze Content
        priority = self._extract_priority(msg_text)
        service = self._extract_service(msg_text, capcodes)
        city = self._extract_city(msg_text)
        
        return P2000Message(
            timestamp=timestamp,
            raw_timestamp=data["ts"],
            capcodes=capcodes,
            message_text=msg_text,
            priority=priority,
            service=service,
            city=city,
            raw_line=line
        )

    def _extract_priority(self, text: str) -> Optional[str]:
        # Common priorities: A1, A2, B1, B2, P 1, P 2, Prio 1, etc.
        match = re.search(r"\b(A1|A2|B1|B2|P\s?1|P\s?2|Prio\s?1|Prio\s?2)\b", text, re.IGNORECASE)
        if match:
            return match.group(1).upper().replace(" ", "")
        return None

    def _extract_service(self, text: str, capcodes: list) -> str:
        text_upper = text.upper()
        
        if "AMBU" in text_upper or "RIT" in text_upper or "A1" in text_upper or "A2" in text_upper:
            # Check if not Police/Fire keywords exist to be sure, but A1/A2 is almost always medical
            if "POL" not in text_upper and "BR" not in text_upper and "BRAND" not in text_upper:
                return "Ambulance"
        
        if "BR" in text_upper or "BRAND" in text_upper or "P 1" in text_upper or "P 2" in text_upper or "PRIO 1" in text_upper:
             return "Brandweer"

        # Specific Fire Brigade keywords
        if "STANK" in text_upper or "GASLUCHT" in text_upper or "OVD-BZ" in text_upper or "HV" in text_upper:
            return "Brandweer"

        if "POL" in text_upper or "ONGEVAL" in text_upper or "ICNUM" in text_upper:
            return "Politie"
            
        if "KNRM" in text_upper:
            return "KNRM"

        if "TRAUMA" in text_upper or "MMT" in text_upper:
            return "Traumahelikopter"

        return "Overige"

    def _extract_city(self, text: str) -> Optional[str]:
        return extract_city_heuristic(text)
