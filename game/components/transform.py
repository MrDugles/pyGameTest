# game/components/transform.py
from dataclasses import dataclass

@dataclass
class Transform:
    x: float
    y: float

@dataclass
class Velocity:
    vx: float
    vy: float
