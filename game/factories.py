# game/factories.py
from game.components.transform import Transform, Velocity
from game.components.render import RectSprite
from game.components.camera import Camera, CameraTarget

def create_boat(world, x: float, y: float) -> int:
    boat = world.create_entity()
    world.add_component(boat, Transform(x, y))
    world.add_component(boat, Velocity(0, 0))
    world.add_component(
        boat,
        RectSprite(
            width=80,
            height=30,
            color=(139, 69, 19),
            layer=1,
        )
    )
    world.add_component(boat, PlayerControlled())
    return boat

def create_camera(world, width: int, height: int) -> int:
    cam = world.create_entity()
    world.add_component(cam, Camera(0, 0, width, height))
    return cam

def create_water(world, screen_width: int, screen_height: int,
                 height_ratio: float) -> int:
    water = world.create_entity()
    water_height = int(screen_height * height_ratio)
    from game.components.transform import Transform
    from game.components.render import RectSprite
    world.add_component(water, Transform(0, screen_height - water_height))
    world.add_component(
        water,
        RectSprite(
            width=screen_width,
            height=water_height,
            color=(0, 105, 148),
            layer=0
        )
    )
    return water
