"""Track pieces and their conversion into the track-description format."""
from dataclasses import dataclass


@dataclass
class Straight:
    length: float  # m


@dataclass
class Arc:
    radius: float  # m, measured at the center line
    angle: float = 90  # degrees
    direction: str = "left"


def to_dict(pieces: list, track_id: str) -> dict:
    """Connect the pieces in order, the last one back to the first (closed loop)."""
    sections = {}
    for i, p in enumerate(pieces):
        if isinstance(p, Straight):
            sections[f"straight_{i}"] = {"type": "straight", "parameters": {"length": p.length}}
        else:
            sections[f"arc_{i}"] = {
                "type": "arc",
                "parameters": {"radius": p.radius, "angle": p.angle, "direction": p.direction},
            }
    names = list(sections)
    connections = [[f"{a}.exit", f"{b}.entry"] for a, b in zip(names, names[1:] + names[:1])]
    return {"id": track_id, "root": {"section": names[0]}, "sections": sections, "connections": connections}
