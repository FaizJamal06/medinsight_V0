from typing import Dict, List


def parse_hl7(hl7_content: str) -> Dict:
    """Parse HL7 message format."""
    segments = hl7_content.split("\n")
    parsed_data = {
        "segments": [],
        "observations": []
    }
    
    for segment in segments:
        if segment.startswith("OBX|"):
            # Observation segment
            fields = segment.split("|")
            if len(fields) >= 6:
                parsed_data["observations"].append({
                    "observation_id": fields[3] if len(fields) > 3 else None,
                    "value": fields[5] if len(fields) > 5 else None,
                    "units": fields[6] if len(fields) > 6 else None,
                })
        parsed_data["segments"].append(segment)
    
    return parsed_data

