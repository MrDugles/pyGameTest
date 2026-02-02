from dataclasses import dataclass
import pygame

@dataclass
class Sprite:
    image: pygame.Surface
    layer: int = 0

@dataclass
class RectSprite:
    width: int
    height: int
    color: tuple[int, int, int]
    layer: int = 0
