import pygame
import random

from config import *
from assets import load_image, play_sound
from bullet import Bullet


class Enemy:

    def __init__(self, now):

        self.image = load_image(ENEMY_IMAGE, width=55)

        x = random.randint(30, WIDTH - 30)

        self.rect = self.image.get_rect(
            midbottom=(x, 0)
        )

        self.mask = pygame.mask.from_surface(self.image)

        self.speed = ENEMY_SPEED
        self.next_shot_time = now + ENEMY_SHOT_DELAY

    def move(self):

        self.rect.y += self.speed

    def shoot(self, now):

        if now < self.next_shot_time:
            return None

        self.next_shot_time = now + ENEMY_SHOT_DELAY

        play_sound("sfx_laser2.ogg")

        return Bullet(
            self.rect.centerx,
            self.rect.bottom,
            LASER_ENEMY,
            ENEMY_LASER_SPEED
        )

    def is_off_screen(self):

        return self.rect.top > HEIGHT

    def draw(self, surface):

        surface.blit(self.image, self.rect)