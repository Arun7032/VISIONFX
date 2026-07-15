import cv2
import random


class Particle:

    def __init__(self, x, y, color):

        self.x = float(x)
        self.y = float(y)

        self.vx = random.uniform(-5.0, 5.0)
        self.vy = random.uniform(-5.0, 5.0)

        self.life = random.randint(25, 50)
        self.max_life = self.life

        self.size = random.randint(2, 4)

        self.color = color

    def update(self):

        self.x += self.vx
        self.y += self.vy

        self.vx *= 0.97
        self.vy *= 0.97

        self.life -= 1

    def draw(self, frame):

        if self.life <= 0:
            return

        alpha = self.life / self.max_life

        overlay = frame.copy()

        radius = max(1, int(self.size * alpha))

        # Colored glow
        cv2.circle(
            overlay,
            (int(self.x), int(self.y)),
            radius + 2,
            self.color,
            -1,
        )

        cv2.addWeighted(
            overlay,
            0.25,
            frame,
            0.75,
            0,
            frame,
        )

        # Bright center
        cv2.circle(
            frame,
            (int(self.x), int(self.y)),
            radius,
            (255, 255, 255),
            -1,
        )


class ParticleSystem:

    def __init__(self):

        self.particles = []

    def emit(self, start, end, color, charge):

        count = int(2 + charge * 10)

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