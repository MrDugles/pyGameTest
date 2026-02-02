from core.world import World
from game.level_loader import Level
from game.systems.input_system import InputSystem
from game.components.camera import Camera
from game.components.transform import Transform
import pygame

class LevelManager:
    def __init__(self, world: World, screen_width: int, screen_height: int) -> None:
        self.world = world
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.current: Level | None = None
        self.input_system: InputSystem | None = None
        self.cutscene_active = False
        self.cutscene_time = 0.0
        self.cutscene_duration = 3.0
        self.next_level_name = "level1"  # для теста

    def load_level(self, name: str) -> None:
        """Загружает новый уровень."""
        print(f"🔄 Loading level: {name}")
        if self.current is not None:
            self.current.unload()
        self.current = Level(name, self.world, self.screen_width, self.screen_height)
        self.current.load()
        self.cutscene_active = False
        self.cutscene_time = 0.0
        print(f"✅ Loaded level: {name}")

    def update(self, dt: float) -> None:
        """Обновляет текущий уровень и управляет кат-сценами."""
        if self.current is None:
            return

        # Обновляем уровень (проверка цели)
        self.current.update(dt)
        
        # Если уровень завершён и кат-сцена ещё не запущена
        if self.current.completed and not self.cutscene_active:
            print("🚀 Starting cutscene...")
            self.start_cutscene()
        
        # Обновляем кат-сцену если активна
        if self.cutscene_active:
            self.update_cutscene(dt)

    def start_cutscene(self) -> None:
        """Запускает кат-сцену."""
        if self.input_system is not None:
            self.input_system.enabled = False  # Блокируем ввод
        self.cutscene_active = True
        self.cutscene_time = 0.0
        print("🎬 Cutscene started!")

    def update_cutscene(self, dt: float) -> None:
        """Кат-сцена длится РОВНО 3 секунды."""
        print(f"⏱️ Cutscene time: {self.cutscene_time:.1f}/{self.cutscene_duration}")
        self.cutscene_time += dt
        
        # Камера двигается
        cams = list(self.world.components_of_type(Camera).values())
        if cams:
            camera = cams[0]
            camera.x += 100 * dt  # медленно едет вправо
            
        # ТОЛЬКО через 3 секунды завершаем
        if self.cutscene_time >= self.cutscene_duration:
            print("✅ 3 секунды прошли, finish_cutscene!")
            self.finish_cutscene()

        # Кат-сцена закончена
        if self.cutscene_time >= self.cutscene_duration:
            self.finish_cutscene()

    def finish_cutscene(self) -> None:
        """Завершает кат-сцену и загружает следующий уровень."""
        print("🎬 Cutscene finished!")
        if self.input_system is not None:
            self.input_system.enabled = True
            
        if self.next_level_name:
            self.load_level(self.next_level_name)
            
        self.cutscene_active = False

    def render_cutscene(self, screen: pygame.Surface) -> None:
        """Рисует эффекты кат-сцены (вызывается из RenderSystem)."""
        if not self.cutscene_active:
            return
            
        progress = self.cutscene_time / self.cutscene_duration
        
        # Затемнение (с 70%)
        if progress > 0.7:
            alpha = int(200 * (progress - 0.7) / 0.3)
            overlay = pygame.Surface((self.screen_width, self.screen_height))
            overlay.fill((0, 0, 0))
            overlay.set_alpha(min(alpha, 255))
            screen.blit(overlay, (0, 0))
        
        # Текст (первые 2 секунды)
        if self.cutscene_time < 2.0:
            font = pygame.font.Font(None, 72)
            text = font.render("УРОВЕНЬ ЗАВЕРШЁН!", True, (255, 255, 255))
            text_rect = text.get_rect(center=(self.screen_width//2, self.screen_height//2))
            screen.blit(text, text_rect)
