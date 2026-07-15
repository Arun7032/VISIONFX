import cv2
import random
from effects.lightning import LightningBeam

class ExplosionParticle:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.vx = random.uniform(-10, 10)
        self.vy = random.uniform(-10, 10)

        self.life = 40

    def update(self):

        self.x += self.vx
        self.y += self.vy

        self.vx *= 0.95
        self.vy *= 0.95

        self.life -= 1

    def draw(self, frame):

        if self.life <= 0:
            return

        cv2.circle(
            frame,
            (int(self.x), int(self.y)),
            3,
            (0, 0, 255),
            -1,
        )


class Explosion:

    def __init__(self):

        self.active = False
        self.particles = []
        self.lightning = LightningBeam()

    def trigger(self, position):

        self.active = True
        self.particles = []

        for _ in range(200):

            self.particles.append(
                ExplosionParticle(
                    position[0],
                    position[1],
                )
            )

    def update(self):

        if not self.active:
            return

        alive = []

        for p in self.particles:

            p.update()

            if p.life > 0:
                alive.append(p)

        self.particles = alive

        if len(self.particles) == 0:
            self.active = False

    def draw(self, frame):

            if not self.active:
                return

            # Bright flash
            overlay = frame.copy()

            for p in self.particles:

                cv2.circle(
                    overlay,
                    (int(p.x), int(p.y)),
                    12,
                    (0, 0, 255),
                    -1,
                )

            cv2.addWeighted(
                overlay,
                0.35,
                frame,
                0.65,
                0,
                frame,
            )

            # -------------------------
            # Shockwave Ring
            # -------------------------

            if len(self.particles) > 0:

                cx = int(sum(p.x for p in self.particles) / len(self.particles))
                cy = int(sum(p.y for p in self.particles) / len(self.particles))

                progress = 1 - (
                    self.particles[0].life / 40
                )

                radius = int(progress * 80)

                cv2.circle(
                    frame,
                    (cx, cy),
                    radius,
                    (0, 0, 255),
                    2,
                )

            # -------------------------
            # Lightning Burst
            # -------------------------

            if len(self.particles) > 0:

                cx = int(sum(p.x for p in self.particles) / len(self.particles))
                cy = int(sum(p.y for p in self.particles) / len(self.particles))

                for _ in range(8):

                    ex = cx + random.randint(-80, 80)
                    ey = cy + random.randint(-80, 80)

                    self.lightning.draw(
                        frame,
                        (cx, cy),
                        (ex, ey),
                        (0, 0, 255),
                        1.0,
                        thickness=2,
                        segments=5,
                    )

            # White plasma cores
            for p in self.particles:

                cv2.circle(
                    frame,
                    (int(p.x), int(p.y)),
                    4,
                    (255, 255, 255),
                    -1,
                )