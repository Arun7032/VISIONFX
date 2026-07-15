import cv2
from effects.glow import GlowRenderer
from effects.lightning import LightningBeam
import numpy as np


class RepulsorBeam:

    def __init__(self):

        self.glow = GlowRenderer()
        self.lightning = LightningBeam()

    def draw(
        self,
        frame,
        start,
        end,
        charge,
    ):
        
        overlay = frame.copy()

        cv2.line(
            overlay,
            start,
            end,
            (255, 180, 80),
            70,
        )

        cv2.addWeighted(
            overlay,
            0.08,
            frame,
            0.92,
            0,
            frame,
        )

        overlay = frame.copy()

        cv2.line(
            overlay,
            start,
            end,
            (255, 220, 150),
            50,
        )

        cv2.addWeighted(
            overlay,
            0.12,
            frame,
            0.88,
            0,
            frame,
        )

        # Bright blue glow
        self.glow.draw_glow_line(
            frame,
            start,
            end,
            (255, 180, 80),
            min(charge * 1.8, 1.0),
        )

        # --------------------------------
        # Main Energy Beam (Polygon)
        # --------------------------------

        dx = end[0] - start[0]
        dy = end[1] - start[1]

        length = (dx * dx + dy * dy) ** 0.5

        if length == 0:
            return

        nx = -dy / length
        ny = dx / length

        beam_radius = int(30 + charge * 15)

        points = np.array([
            (
                int(start[0] + nx * beam_radius),
                int(start[1] + ny * beam_radius),
            ),
            (
                int(start[0] - nx * beam_radius),
                int(start[1] - ny * beam_radius),
            ),
            (
                int(end[0] - nx * beam_radius),
                int(end[1] - ny * beam_radius),
            ),
            (
                int(end[0] + nx * beam_radius),
                int(end[1] + ny * beam_radius),
            ),
        ])

        cv2.fillConvexPoly(
            frame,
            points,
            (255, 210, 120),
        )

        cv2.circle(
            frame,
            start,
            beam_radius,
            (255, 210, 120),
            -1,
        )

        cv2.circle(
            frame,
            end,
            beam_radius,
            (255, 210, 120),
            -1,
        )

        beam_radius = int(14 + charge * 8)

        points = np.array([
            (
                int(start[0] + nx * beam_radius),
                int(start[1] + ny * beam_radius),
            ),
            (
                int(start[0] - nx * beam_radius),
                int(start[1] - ny * beam_radius),
            ),
            (
                int(end[0] - nx * beam_radius),
                int(end[1] - ny * beam_radius),
            ),
            (
                int(end[0] + nx * beam_radius),
                int(end[1] + ny * beam_radius),
            ),
        ])

        cv2.fillConvexPoly(
            frame,
            points,
            (255, 255, 255),
        )

        cv2.circle(
            frame,
            start,
            beam_radius,
            (255, 255, 255),
            -1,
        )

        cv2.circle(
            frame,
            end,
            beam_radius,
            (255, 255, 255),
            -1,
        )

        # --------------------------------
        # Palm Energy Nozzle
        # --------------------------------

        cv2.circle(
            frame,
            start,
            42,
            (255, 210, 120),
            -1,
        )

        cv2.circle(
            frame,
            start,
            22,
            (255, 255, 255),
            -1,
        )

        # Small electrical arcs
        self.lightning.draw(
            frame,
            start,
            end,
            (255, 255, 255),
            charge * 0.4,
            thickness=1,
            segments=6,
        )

        