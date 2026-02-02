# game/systems/input_system.py
import pygame
from core.ecs import System
from game.components.transform import Transform
from game.components.transform import Velocity
from game.components.player import PlayerControlled

class InputSystem(System):
    def __init__(self, speed: float = 200.0) -> None:
        self.speed = speed

    def update(self, world, dt: float) -> None:
        keys = pygame.key.get_pressed()

        for eid, (tr, vel, player) in world.query(Transform, Velocity, PlayerControlled):
            vel.vx = (keys[pygame.K_d] - keys[pygame.K_a]) * self.speed
            vel.vy = (keys[pygame.K_s] - keys[pygame.K_w]) * self.speed
