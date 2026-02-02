# game/components/camera.py
from dataclasses import dataclass

@dataclass
class Camera:
    x: float
    y: float
    width: int
    height: int
    zoom: float = 1.0

@dataclass
class CameraTarget:
    """Навешиваем на сущность, за которой должна следить камера."""
    pass
