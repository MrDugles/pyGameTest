# game/systems/movement.py
from core.ecs import System
from game.components.transform import Transform, Velocity

class MovementSystem(System):
    def update(self, world, dt: float) -> None:
        for eid, (tr, vel) in world.query(Transform, Velocity):
            tr.x += vel.vx * dt
            tr.y += vel.vy * dt
