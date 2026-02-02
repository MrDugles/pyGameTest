from core.ecs import System
import pygame

class UISystem(System):
    def __init__(self, level_manager, screen: pygame.Surface) -> None:
        self.level_manager = level_manager
        self.screen = screen

    def update(self, world, dt: float) -> None:
        if not self.level_manager.cutscene_active:
            return
            
        progress = self.level_manager.cutscene_time / self.level_manager.cutscene_duration
        
        # Затемнение экрана (с 70% времени кат-сцены)
        if progress > 0.7:
            alpha = int(200 * (progress - 0.7) / 0.3)
            overlay = pygame.Surface((self.screen.get_width(), self.screen.get_height()))
            overlay.fill((0, 0, 0))
            overlay.set_alpha(min(alpha, 255))
            self.screen.blit(overlay, (0, 0))
        
        # Текст кат-сцены (первые 2 секунды)
        if self.level_manager.cutscene_time < 2.0:
            font = pygame.font.Font(None, 72)
            text = font.render("УРОВЕНЬ ЗАВЕРШЁН!", True, (255, 255, 255))
            text_rect = text.get_rect(center=(self.screen.get_width()//2, self.screen.get_height()//2))
            self.screen.blit(text, text_rect)
