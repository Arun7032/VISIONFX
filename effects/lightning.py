import cv2
import random


class LightningBeam:

    def draw(
        self,
        frame,
        start,
        end,
        color,
        charge,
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
                max_offset = int(5 + charge * 20)

                x += random.randint(-max_offset, max_offset)
                y += random.randint(-max_offset, max_offset)

            points.append((x, y))

        for i in range(len(points) - 1):

            # Main lightning bolt
            cv2.line(
                frame,
                points[i],
                points[i + 1],
                color,
                thickness,
            )

            # Random branch lightning
            if random.random() < 0.25:

                branch_start = points[i]

                branch_end = (
                    branch_start[0] + random.randint(-20, 20),
                    branch_start[1] + random.randint(-20, 20),
                )

                cv2.line(
                    frame,
                    branch_start,
                    branch_end,
                    color,
                    1,
                )