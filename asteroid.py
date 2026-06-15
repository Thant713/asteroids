import random

import pygame

import circleshape
import constants
from logger import log_event


class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen, "white", self.position, self.radius, constants.LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        randomAngle = random.uniform(20, 50)
        velocity1 = self.velocity.rotate(randomAngle)
        velocity2 = self.velocity.rotate(-randomAngle)

        new_asteroid1 = Asteroid(
            self.position.x,
            self.position.y,
            self.radius - constants.ASTEROID_MIN_RADIUS,
        )
        new_asteroid2 = Asteroid(
            self.position.x,
            self.position.y,
            self.radius - constants.ASTEROID_MIN_RADIUS,
        )

        new_asteroid1.velocity = velocity1 * 1.2
        new_asteroid2.velocity = velocity2 * 1.2
