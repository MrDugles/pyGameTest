# main.py
import pygame
from core.world import World
from game.systems.movement import MovementSystem
from game.systems.camera import CameraSystem
from game.systems.rendering import RenderSystem
from game.systems.input_system import InputSystem
from game.systems.ui_system import UISystem  # ← импорт UI системы
from game.level_manager import LevelManager

def main():
    pygame.init()
    screen_width, screen_height = 800, 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    clock = pygame.time.Clock()

    world = World()

    # LevelManager (раньше, чтобы системы могли к нему обращаться)
    level_manager = LevelManager(world, screen_width, screen_height)

    # Системы ввода
    input_system = InputSystem(speed=200)
    world.add_system(input_system)
    level_manager.input_system = input_system  # связь

    # Основные игровые системы
    world.add_system(MovementSystem())
    world.add_system(CameraSystem())

    # RenderSystem (чисто 2D графика)
    render_system = RenderSystem(screen)
    world.add_system(render_system)

    # UI система (кат-сцены, текст) - ПОСЛЕ RenderSystem!
    ui_system = UISystem(level_manager, screen)
    world.add_system(ui_system)

    # Загрузка первого уровня
    level_manager.load_level("level1")

    running = True
    while running:
        dt = clock.tick(60) / 1000.0
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        level_manager.update(dt)
        world.update(dt)

    pygame.quit()

if __name__ == "__main__":
    main()
