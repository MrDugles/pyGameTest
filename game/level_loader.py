from core.world import World
from game.components.transform import Transform, Velocity
from game.components.render import RectSprite
from game.components.camera import Camera, CameraTarget
from game.components.player import PlayerControlled


class Level:
    def __init__(
        self, name: str, world: World, screen_width: int, screen_height: int
    ) -> None:
        self.name = name
        self.world = world
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.entities: list[int] = []
        self.completed = False
        self.player_entity: int | None = None
        self.goal_x = 300.0  # ← ЛОГИКА УРОВНЯ ЗДЕСЬ!

    def load(self) -> None:
        print(f"🔄 Loading level: {self.name}")
        """Создаёт все сущности уровня."""
        # лодка (игрок)
        boat = self.world.create_entity()
        print(f"🚤 Created boat entity: {boat}")
        self.world.add_component(boat, Transform(100, 350))
        self.world.add_component(boat, Velocity(0, 0))
        self.world.add_component(
            boat,
            RectSprite(
                width=80,
                height=30,
                color=(139, 69, 19),
                layer=1,
            ),
        )
        self.world.add_component(boat, CameraTarget())
        self.world.add_component(boat, PlayerControlled())
        self.entities.append(boat)
        self.player_entity = boat  # ← запоминаем для проверки цели
        print(f"✅ Player entity set to: {self.player_entity}")

        # вода
        water_height = self.screen_height // 3
        water = self.world.create_entity()
        self.world.add_component(water, Transform(0, self.screen_height - water_height))
        self.world.add_component(
            water,
            RectSprite(
                width=self.screen_width,
                height=water_height,
                color=(0, 105, 148),
                layer=0,
            ),
        )
        self.entities.append(water)

        # камера
        cam = self.world.create_entity()
        self.world.add_component(
            cam, Camera(0, 0, self.screen_width, self.screen_height)
        )
        self.entities.append(cam)

    def unload(self) -> None:
        print(f"🗑️ Unloading level: {self.name}")
        for eid in self.entities:
            self.world.destroy_entity(eid)
        self.entities.clear()
        self.player_entity = None

    def update(self, dt: float) -> None:
        if self.player_entity is None:
            return

        player_transform = self.world.get_component(self.player_entity, Transform)
        if player_transform and player_transform.x >= self.goal_x:
            self.completed = True
            print(f"Level {self.name} completed!")
            # НЕ запускаем кат-сцену здесь — это сделает LevelManager
