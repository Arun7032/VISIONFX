import cv2
import random
import math
import time


class LightningBeam:

    def draw(
        self,
        frame,
        start,
        end,
        color,
        charge,
        thickness=2,
        segments=20,
    ):

        x1, y1 = start
        x2, y2 = end

        points = []

        max_offset = int(8 + charge * 35)

        # -------------------------
        # Main bolt points
        # -------------------------

        for i in range(segments + 1):

            t = i / segments

            x = int(x1 + (x2 - x1) * t)
            y = int(y1 + (y2 - y1) * t)

            # ********
            # if 0 < i < segments:

            #     x += random.randint(-max_offset, max_offset)
            #     y += random.randint(-max_offset, max_offset)
            # ***** replaced be the below, for better animation

            if 0 < i < segments:

                wave = math.sin(
                    time.time() * 8 +
                    i * 0.7
                ) * (3 + charge * 8)

                x += int(wave)
                y += random.randint(-max_offset, max_offset)
            # *******---

            points.append((x, y))

        # -------------------------
        # Glow Layer
        # -------------------------

        glow = frame.copy()

        for i in range(len(points) - 1):

            cv2.line(
                glow,
                points[i],
                points[i + 1],
                color,
                thickness + 6,
            )

        cv2.addWeighted(
            glow,
            0.20,
            frame,
            0.80,
            0,
            frame,
        )

        # -------------------------
        # Main Bolt
        # -------------------------

        for i in range(len(points) - 1):

            cv2.line(
                frame,
                points[i],
                points[i + 1],
                color,
                thickness + int(charge * 3),
            )

            # White hot center
            cv2.line(
                frame,
                points[i],
                points[i + 1],
                (255, 255, 255),
                1,
            )

        # -------------------------
        # Branches
        # -------------------------

        branch_count = int(4 + charge * 12)

        for _ in range(branch_count):

            idx = random.randint(1, len(points) - 2)

            sx, sy = points[idx]

            angle_x = random.randint(-50, 50)
            angle_y = random.randint(-50, 50)

            ex = sx + angle_x
            ey = sy + angle_y

            cv2.line(
                frame,
                (sx, sy),
                (ex, ey),
                color,
                random.randint(1, 2),
            )

            cv2.line(
                frame,
                (sx, sy),
                (ex, ey),
                (255, 255, 255),
                1,
            )