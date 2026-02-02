import pygame  # ← ПЕРЕМЕСТИ СЮДА
from dataclasses import dataclass
from abc import ABC, abstractmethod
from typing import Optional

@dataclass
class CutsceneContext:
    """Контекст для кат-сцены: ссылки на мир, системы, уровень."""
    world: 'any'  # ← добавь двоеточие и кавычки
    input_system: 'any'
    level_manager: 'any'
    screen_width: int
    screen_height: int

class Cutscene(ABC):
    def __init__(self):
        self.time = 0.0
        self.duration = 3.0
        self.active = False

    @abstractmethod
    def update(self, context: CutsceneContext, dt: float) -> None:
        """Обновляет логику кат-сцены."""
        pass

    @abstractmethod
    def render(self, screen: pygame.Surface, context: CutsceneContext) -> None:
        """Рисует эффекты кат-сцены поверх игры."""
        pass

    def start(self) -> None:
        self.time = 0.0
        self.active = True

    def is_finished(self) -> bool:
        return self.time >= self.duration
