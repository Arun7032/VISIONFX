import math
import time
import cv2


class EnergyOrb:

    def __init__(self):
        self.x = None
        self.y = None

    def update(self, target):

        tx, ty = target

        if self.x is None:
            self.x = tx
            self.y = ty

        # Smooth movement (inertia)
        self.x += (tx - self.x) * 0.20
        self.y += (ty - self.y) * 0.20

    def draw(self, frame, charge):

        pulse = (math.sin(time.time() * 8) + 1) / 2

        radius = int(
            10
            + charge * 20
            + pulse * (2 + charge * 6)
        )

        if charge < 0.33:
            color = (0, 255, 0)
        elif charge < 0.66:
            color = (0, 255, 255)
        else:
            color = (0, 165, 255)

        # Glow layers
        for r in range(radius + 12, radius, -3):

            overlay = frame.copy()

            cv2.circle(
                overlay,
                (int(self.x), int(self.y)),
                r,
                color,
                -1,
            )

            cv2.addWeighted(
                overlay,
                0.08,
                frame,
                0.92,
                0,
                frame,
            )

        # Bright core
        cv2.circle(
            frame,
            (int(self.x), int(self.y)),
            radius,
            color,
            -1,
        )

        # White center
        cv2.circle(
            frame,
            (int(self.x), int(self.y)),
            max(2, radius // 3),
            (255, 255, 255),
            -1,
        )

        for _ in range(int(charge * 8)):

            import random

            angle = random.uniform(0, 6.28)

            dist = random.randint(radius + 3, radius + 10)

            x = int(self.x + dist * math.cos(angle))
            y = int(self.y + dist * math.sin(angle))

            cv2.circle(
                frame,
                (x, y),
                1,
                color,
                -1,
            )