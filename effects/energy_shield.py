import cv2
import math
import time
import random

from effects.lightning import LightningBeam


class EnergyShield:

    def __init__(self):

        self.lightning = LightningBeam()

    def hexagon(self, frame, center, radius, color, rotation=0, thickness=2, ):

        import math
        import numpy as np
        import cv2

        points = []

        for i in range(6):

            angle = math.radians(
                60 * i - 30 + rotation
            )

            x = int(
                center[0] +
                radius * math.cos(angle)
            )

            y = int(
                center[1] +
                radius * math.sin(angle)
            )

            points.append((x, y))

        cv2.polylines(
            frame,
            [np.array(points)],
            True,
            color,
            thickness,
        )

    def draw(self, frame, center):

        x, y = center

        t = time.time()

        radius = 130 + int(12 * math.sin(t * 5))

        color = (255, 180, 0)

        # Outer glow
        overlay = frame.copy()

        cv2.circle(
            overlay,
            (x, y),
            radius + 20,
            color,
            8,
        )

        cv2.addWeighted(
            overlay,
            0.25,
            frame,
            0.75,
            0,
            frame,
        )

        # Main shield
        cv2.circle(
            frame,
            (x, y),
            radius,
            color,
            4,
        )

        # Outer Hexagon
        rotation = time.time() * 60

        self.hexagon(
            frame,
            (x, y),
            radius + 28,
            color,
            rotation,
            2,
        )

        # Inner Hexagon
        self.hexagon(
            frame,
            (x, y),
            radius - 28,
            color,
            -rotation,
            2,
        )

        # --------------------------------
        # Electric Shield Arcs
        # --------------------------------

        if random.random() < 0.35:

            angle1 = random.uniform(0, 2 * math.pi)
            angle2 = angle1 + random.uniform(-0.7, 0.7)

            p1 = (
                int(x + (radius - 18) * math.cos(angle1)),
                int(y + (radius - 18) * math.sin(angle1)),
            )

            p2 = (
                int(x + (radius + 18) * math.cos(angle2)),
                int(y + (radius + 18) * math.sin(angle2)),
            )

            self.lightning.draw(
                frame,
                p1,
                p2,
                (255, 255, 255),
                0.8,
                thickness=1,
                segments=4,
            )

        # Inner rotating ring
        angle = t * 120

        for i in range(12):

            a = math.radians(angle + i * 30)

            px = int(x + (radius - 20) * math.cos(a))
            py = int(y + (radius - 20) * math.sin(a))

            cv2.circle(
                frame,
                (px, py),
                4,
                (255, 255, 255),
                -1,
            )

        # Core
        cv2.circle(
            frame,
            (x, y),
            6,
            (255, 255, 255),
            -1,
        )