import cv2
import math
import time


class RepulsorImpact:

    def draw(self, frame, center):

        x, y = center

        pulse = (math.sin(time.time() * 10) + 1) / 2

        outer = int(55 + pulse * 10)
        middle = int(35 + pulse * 6)
        inner = int(18 + pulse * 3)

        # Large Energy Glow
        overlay = frame.copy()

        cv2.circle(
            overlay,
            (x, y),
            outer,
            (255, 210, 120),
            -1,
        )

        cv2.addWeighted(
            overlay,
            0.18,
            frame,
            0.82,
            0,
            frame,
        )

        # Outer Ring
        cv2.circle(
            frame,
            (x, y),
            outer,
            (255, 210, 120),
            3,
        )

        # Middle Energy
        cv2.circle(
            frame,
            (x, y),
            middle,
            (255, 230, 180),
            -1,
        )

        # White Hot Core
        cv2.circle(
            frame,
            (x, y),
            inner,
            (255, 255, 255),
            -1,
        )

        # Small Energy Rays
        for i in range(8):

            angle = time.time() * 4 + i * math.pi / 4

            x2 = int(x + math.cos(angle) * outer)
            y2 = int(y + math.sin(angle) * outer)

            cv2.line(
                frame,
                (x, y),
                (x2, y2),
                (255, 255, 255),
                2,
            )