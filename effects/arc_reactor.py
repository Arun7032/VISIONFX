import cv2
import math
import time


class ArcReactor:

    def draw(self, frame, center,charge,):

        x, y = center

        t = time.time()

        pulse = (math.sin(t * 6) + 1) / 2

        radius = int(
            16 +
            charge * 24 +
            pulse * 5
        )

        if charge < 0.3:
            blue = (255, 120, 0)

        elif charge < 0.7:
            blue = (255, 200, 80)

        else:
            blue = (255, 255, 255)

        # Glow
        overlay = frame.copy()

        cv2.circle(
            overlay,
            (x, y),
            radius + 18,
            blue,
            -1,
        )

        cv2.addWeighted(
            overlay,
            0.10 + charge * 0.45,
            frame,
            0.82,
            0,
            frame,
        )

        # Outer Ring
        cv2.circle(
            frame,
            (x, y),
            radius + 6,
            blue,
            2,
        )

        rotation = time.time() * (120 + charge * 240)

        for r in [radius + 2, radius + 10]:

            for i in range(6):

                angle = math.radians(
                    rotation + i * 60
                )

                px = int(
                    x + r * math.cos(angle)
                )

                py = int(
                    y + r * math.sin(angle)
                )

                cv2.circle(
                    frame,
                    (px, py),
                    2,
                    (255, 255, 255),
                    -1,
                )

        # Inner Ring
        cv2.circle(
            frame,
            (x, y),
            radius,
            (255,255,255),
            2,
        )

        cv2.circle(
            frame,
            (x, y),
            radius - 2,
            (255, 255, 255),
            1,
        )

        # Full Charge Halo

        if charge > 0.95:

            overlay = frame.copy()

            cv2.circle(
                overlay,
                (x, y),
                radius + 35,
                (255, 255, 255),
                3,
            )

            cv2.addWeighted(
                overlay,
                0.35,
                frame,
                0.65,
                0,
                frame,
            )

        # Core
        cv2.circle(
            frame,
            (x, y),
            radius - 5,
            blue,
            -1,
        )

        cv2.circle(
            frame,
            (x, y),
            5,
            (255,255,255),
            -1,
        )

        # -----------------------------
        # Repulsor Flash
        # -----------------------------

        if charge >= 0.95:

            overlay = frame.copy()

            cv2.circle(
                overlay,
                (x, y),
                radius + 45,
                (255, 255, 255),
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