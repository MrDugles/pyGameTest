from typing import Optional, Dict
import pygame
from game.scenes.cutscenes.base import Cutscene, CutsceneContext
from game.scenes.cutscenes.level_complete import LevelCompleteCutscene  # ← добавь это

class CutsceneManager:
    def __init__(self, world, input_system, level_manager, screen_width: int, screen_height: int):
        self.context = CutsceneContext(
            world=world,
            input_system=input_system,
            level_manager=level_manager,
            screen_width=screen_width,
            screen_height=screen_height
        )
        self.current_cutscene: Optional[Cutscene] = None
        self.available_scenes: Dict[str, type[Cutscene]] = {
            "level_complete": LevelCompleteCutscene,
        }

    def start_cutscene(self, cutscene_name: str) -> None:
        """Запускает кат-сцену по имени."""
        if cutscene_name in self.available_scenes:
            self.current_cutscene = self.available_scenes[cutscene_name]()
            self.current_cutscene.start()
            print(f"🎬 Starting cutscene: {cutscene_name}")
        else:
            print(f"❌ Cutscene '{cutscene_name}' not found")

    def update(self, dt: float) -> None:
        """Обновляет текущую кат-сцену."""
        if self.current_cutscene and self.current_cutscene.active:
            self.current_cutscene.update(self.context, dt)
            
            if self.current_cutscene.is_finished():
                self.finish_cutscene()

    def render(self, screen: pygame.Surface) -> None:
        """Рисует эффекты текущей кат-сцены."""
        if self.current_cutscene and self.current_cutscene.active:
            self.current_cutscene.render(screen, self.context)

    def finish_cutscene(self) -> None:
        """Завершает кат-сцену."""
        # включаем управление
        if self.context.input_system:
            self.context.input_system.enabled = True
            
        # переходим к следующему уровню
        if self.context.level_manager.next_level_name:
            self.context.level_manager.load_level(self.context.level_manager.next_level_name)
            
        self.current_cutscene = None
        print("🎬 Cutscene finished!")
