# core/ecs.py
from dataclasses import dataclass
from typing import Type, Dict, Set, Any, Iterable

EntityId = int

class System:
    def update(self, world: "World", dt: float) -> None:
        raise NotImplementedError

