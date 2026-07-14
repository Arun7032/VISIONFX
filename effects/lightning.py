import cv2
import random


class LightningBeam:

    def draw(
        self,
        frame,
        start,
        end,
        color,
        thickness=2,
        segments=18,
    ):

        x1, y1 = start
        x2, y2 = end

        points = []

        for i in range(segments + 1):

            t = i / segments

            x = int(x1 + (x2 - x1) * t)
            y = int(y1 + (y2 - y1) * t)

            if i != 0 and i != segments:
                x += random.randint(-8, 8)
                y += random.randint(-8, 8)

            points.append((x, y))

        for i in range(len(points) - 1):

            cv2.line(
                frame,
                points[i],
                points[i + 1],
                color,
                thickness,
            )