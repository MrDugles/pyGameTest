from core.ecs import System
from game.components.transform import Transform
from game.components.render import Sprite, RectSprite
from game.components.camera import Camera
import pygame

class RenderSystem(System):
    def __init__(self, screen: pygame.Surface) -> None:  # ← убрали level_manager
        self.screen = screen
        self.bg_color = (135, 206, 235)

    def update(self, world, dt: float) -> None:
        self.screen.fill(self.bg_color)

        # Камера
        cameras = list(world.components_of_type(Camera).values())
        cam = cameras[0] if cameras else None
        cam_x = cam.x if cam else 0
        cam_y = cam.y if cam else 0

        # Список для рендера
        draw_list = []

        # Sprite
        for eid, (tr, spr) in world.query(Transform, Sprite):
            rect = spr.image.get_rect()
            rect.center = (tr.x - cam_x, tr.y - cam_y)
            draw_list.append((spr.layer, spr.image, rect))

        # RectSprite (лодка, вода)
        for eid, (tr, rspr) in world.query(Transform, RectSprite):
            surf = pygame.Surface((rspr.width, rspr.height), pygame.SRCALPHA)
            surf.fill(rspr.color)
            rect = surf.get_rect()
            rect.topleft = (tr.x - cam_x, tr.y - cam_y)
            draw_list.append((rspr.layer, surf, rect))

        # Сортируем по слоям
        draw_list.sort(key=lambda item: item[0])
        for _, img, rect in draw_list:
            self.screen.blit(img, rect)

        pygame.display.flip()
