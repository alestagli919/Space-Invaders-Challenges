import pygame
import random

from config import *
from assets import load_image


class Obstacle:
    """An obstacle that the player must avoid"""

    def __init__(self, size=None, center=None,
                 fragment=False, drift=0):

        if size is None:
            size = random.randint(
                OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE
            )

        self.size = size
        self.fragment = fragment
        self.drift = drift

        image_name = random.choice(METEOR_IMAGES)

        self.image = load_image(image_name, width=size)
        self.original_image = self.image

        x = random.randint(0, WIDTH - size)
        self.rect = self.image.get_rect(bottomleft=(x, 0))

        if center is not None:
            self.rect.center = center

        self.speed = random.randint(2, 7)

        # Rotation
        self.angle = 0
        self.rotation_speed = random.choice([-3, -2, 2, 3])

        # Collision mask
        self.mask = pygame.mask.from_surface(self.image)

    def move(self):
        """Move and rotate the obstacle"""

        self.rect.y += self.speed
        self.rect.x += self.drift

        center = self.rect.center

        self.angle = (self.angle + self.rotation_speed) % 360

        self.image = pygame.transform.rotate(
            self.original_image, self.angle
        )

        self.rect = self.image.get_rect(center=center)

        self.mask = pygame.mask.from_surface(self.image)

    def split(self):
        """Split a large meteor into two smaller meteors"""

        if self.fragment or self.size < METEOR_SPLIT_MIN_SIZE:
            return []

        new_size = self.size // 2

        x, y = self.rect.center

        return [
            Obstacle(
                new_size,
                (x - new_size // 2, y),
                True,
                -METEOR_FRAGMENT_DRIFT
            ),
            Obstacle(
                new_size,
                (x + new_size // 2, y),
                True,
                METEOR_FRAGMENT_DRIFT
            )
        ]

    def is_off_screen(self):
        """Check if the obstacle has left the screen"""

        return (
            self.rect.top > HEIGHT
            or self.rect.right < 0
            or self.rect.left > WIDTH
        )

    def draw(self, surface):
        """Draw the obstacle on the given surface"""

        surface.blit(self.image, self.rect)