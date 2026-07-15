import cv2
import math
import time
import random
from effects.lightning import LightningBeam

from engine.power import Power


class EnergyOrb:

    def __init__(self):

        self.x = None
        self.y = None
        self.lightning = LightningBeam()

    def update(self, target):

        tx, ty = target

        if self.x is None:
            self.x = tx
            self.y = ty

        self.x += (tx - self.x) * 0.25
        self.y += (ty - self.y) * 0.25

    def draw(self, frame, charge, power):

        if self.x is None:
            return

        pulse = (math.sin(time.time() * 10) + 1) / 2

        base_radius = (
            12 +
            charge * 32 +
            pulse * (4 + charge * 10)
        )

        wobble = 0

        if charge > 0.80:

            wobble = math.sin(time.time() * 25) * charge * 4

        radius = int(base_radius + wobble)

        # ----------------------------
        # Color
        # ----------------------------

        if power == Power.PLASMA:

            if charge < 0.25:
                color = (0,255,0)
            elif charge < 0.50:
                color = (0,255,255)
            elif charge < 0.75:
                color = (0,165,255)
            else:
                color = (0,0,255)

        elif power == Power.FIRE:

            color = (0,140,255)

        elif power == Power.ICE:

            color = (255,255,0)

        elif power == Power.LIGHTNING:

            color = (255,255,255)

        elif power == Power.DARK:

            color = (180,0,180)

        elif power == Power.SHIELD:

            color = (255,180,0)

        # ----------------------------
        # Large Glow
        # ----------------------------

        for r in range(radius + 50, radius, -2):

            alpha = max(0.02, 0.18 - (r-radius)*0.003)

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
                alpha,
                frame,
                1-alpha,
                0,
                frame,
            )

        # ----------------------------
        # Outer Plasma Ring
        # ----------------------------

        cv2.circle(
            frame,
            (int(self.x), int(self.y)),
            radius+4,
            color,
            2,
        )

        # ----------------------------
        # Rotating Plasma Ring
        # ----------------------------

        t = time.time() * 4

        spark_count = 8 + int(charge * 8)

        ring_points = []

        for i in range(spark_count):

            angle = (2 * math.pi * i / spark_count) + t

            orbit = radius + 8

            x = int(self.x + orbit * math.cos(angle))
            y = int(self.y + orbit * math.sin(angle))

            ring_points.append((x, y))

            cv2.circle(
                frame,
                (x, y),
                2,
                (255, 255, 255),
                -1,
            )

            cv2.circle(
                frame,
                (x, y),
                4,
                color,
                1,
            )

        # ----------------------------
        # Electric Arcs
        # ----------------------------

        for point in ring_points:

            if random.random() < 0.35:

                self.lightning.draw(
                    frame,
                    (int(self.x), int(self.y)),
                    point,
                    (255, 255, 255),
                    charge,
                    thickness=1,
                    segments=4,
                )
        # ----------------------------
        # Plasma Core
        # ----------------------------

        for i in range(3):

            overlay = frame.copy()

            r = radius - i * 4

            alpha = 0.12 - i * 0.03

            cv2.circle(
                overlay,
                (int(self.x), int(self.y)),
                r,
                color,
                -1,
            )

            cv2.addWeighted(
                overlay,
                alpha,
                frame,
                1 - alpha,
                0,
                frame,
            )

        offset_x = int(math.sin(time.time() * 18) * charge * 2)
        offset_y = int(math.cos(time.time() * 16) * charge * 2)

        cv2.circle(
            frame,
            (
                int(self.x + offset_x),
                int(self.y + offset_y),
            ),
            radius,
            color,
            -1,
        )

        # ----------------------------
        # Bright Center
        # ----------------------------

        cv2.circle(
            frame,
            (int(self.x), int(self.y)),
            max(4, radius//3),
            (255,255,255),
            -1,
        )