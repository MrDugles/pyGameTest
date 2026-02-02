# game/systems/camera.py
from core.ecs import System
from game.components.transform import Transform
from game.components.camera import Camera, CameraTarget

class CameraSystem(System):
    def update(self, world, dt: float) -> None:
        # одна камера
        cameras = list(world.components_of_type(Camera).items())
        if not cameras:
            return
        cam_eid, cam = cameras[0]

        # ищем таргет (например, игрока)
        targets = list(world.query(Transform, CameraTarget))
        if not targets:
            return
        _, (t_transform, _) = targets[0]

        # простое следование
        cam.x = t_transform.x - cam.width / 2
        cam.y = t_transform.y - cam.height / 2
