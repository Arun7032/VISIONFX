import cv2
import random


class Particle:
    def __init__(self, x, y, color):

        self.x = float(x)
        self.y = float(y)

        self.vx = random.uniform(-2.5, 2.5)
        self.vy = random.uniform(-2.5, 2.5)

        self.life = random.randint(15, 30)

        self.color = color

    def update(self):

        self.x += self.vx
        self.y += self.vy

        self.life -= 1

    def draw(self, frame):

        if self.life > 0:

            cv2.circle(
                frame,
                (int(self.x), int(self.y)),
                2,
                self.color,
                -1,
            )


class ParticleSystem:

    def __init__(self):

        self.particles = []

    def emit(self, start, end, color, charge):

        count = int(2 + charge * 8)

        for _ in range(count):

            t = random.random()

            x = start[0] + (end[0] - start[0]) * t
            y = start[1] + (end[1] - start[1]) * t

            self.particles.append(
                Particle(x, y, color)
            )

    def update(self):

        alive = []

        for particle in self.particles:

            particle.update()

            if particle.life > 0:
                alive.append(particle)

        self.particles = alive

    def draw(self, frame):

        for particle in self.particles:
            particle.draw(frame)
            