import pygame
from assets import load_image
from config import HEIGHT


class Bullet:

    def __init__(self, x, y, image_name, speed):
        self.image = load_image(image_name, width=9)
        self.speed = speed

        if speed > 0:
            self.image = pygame.transform.flip(
                self.image, False, True
            )
            self.rect = self.image.get_rect(midtop=(x, y))
        else:
            self.rect = self.image.get_rect(midbottom=(x, y))

        self.mask = pygame.mask.from_surface(self.image)

    def move(self):
        self.rect.y += self.speed

    def is_off_screen(self):
        return self.rect.bottom < 0 or self.rect.top > HEIGHT

    def draw(self, surface):
        surface.blit(self.image, self.rect)