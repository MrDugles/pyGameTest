import pygame
import math
from .base import Cutscene, CutsceneContext
from game.components.transform import Transform
from game.components.camera import Camera

class LevelCompleteCutscene(Cutscene):
    def __init__(self):
        super().__init__()
        self.duration = 3.0

    def update(self, context: CutsceneContext, dt: float) -> None:
        self.time += dt

        # БЛОКИРУЕМ ВВОД
        if context.input_system:
            context.input_system.enabled = False

        # НАХОДИМ КАМЕРУ
        cams = list(context.world.components_of_type(Camera).values())
        if not cams:
            return
        camera = cams[0]

        total_duration = self.duration

        # ЭТАП 1: камера едет вправо (0.0 → 1.5 сек)
        if self.time < 1.5:
            progress = self.time / 1.5
            camera.x = 2000 + progress * 1000  # x=2000 → 3000
            camera.y = 300

        # ЭТАП 2: зум + пауза (1.5 → 2.5 сек)
        elif self.time < 2.5:
            camera.x = 3000
            camera.y = 300
            zoom_progress = (self.time - 1.5) / 1.0
            camera.zoom = 1.0 + zoom_progress * 0.5  # 1.0 → 1.5x

        # ЭТАП 3: возврат к игроку + затемнение (2.5 → 3.0 сек)
        elif self.time < 3.0:
            player_transform = context.world.get_component(
                context.level_manager.current.player_entity, Transform
            )
            if player_transform:
                camera.x = player_transform.x - context.screen_width / 2
                camera.y = player_transform.y - context.screen_height / 2
                camera.zoom = 1.0

    def render(self, screen: pygame.Surface, context: CutsceneContext) -> None:
        # ТЕМНЕНИЕ ЭКРАНА
        progress = self.time / self.duration
        if progress > 0.8:  # затемнение с 80%
            alpha = int(200 * (progress - 0.8) / 0.2)
            overlay = pygame.Surface((context.screen_width, context.screen_height))
            overlay.fill((0, 0, 0))
            overlay.set_alpha(min(alpha, 255))
            screen.blit(overlay, (0, 0))

        # ТЕКСТ КАТ-СЦЕНЫ
        if self.time < 2.0:
            font = pygame.font.Font(None, 74)
            text = font.render("УРОВЕНЬ ЗАВЕРШЁН!", True, (255, 255, 255))
            text_rect = text.get_rect(center=(context.screen_width//2, context.screen_height//2))
            screen.blit(text, text_rect)
