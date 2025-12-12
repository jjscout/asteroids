import random

import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event, log_state


class Asteroid(CircleShape):
    def init(x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle_change = random.uniform(20, 50)
        new_direction1 = self.velocity.rotate(angle_change)
        new_direction2 = self.velocity.rotate(-angle_change)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = 1.2 * new_direction1
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = 1.2 * new_direction2
