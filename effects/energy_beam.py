import cv2
from effects.glow import GlowRenderer
from effects.lightning import LightningBeam
from effects.particles import ParticleSystem
from effects.spring import SpringPoint

import time
import math

class EnergyBeam:

    def __init__(self):

        self.glow = GlowRenderer()
        self.lightning = LightningBeam()
        self.particles = ParticleSystem()
        self.spring_start = SpringPoint()
        self.spring_end = SpringPoint()

    def draw(
        self,
        frame,
        start,
        end,
        charge,
    ):
        
        start = self.spring_start.update(start)
        end = self.spring_end.update(end)

        if charge < 0.33:
            color = (0, 255, 0)

        elif charge < 0.66:
            color = (0, 255, 255)

        else:
            color = (0, 165, 255)

        # -----------------------------
        # Pulse animation
        # -----------------------------

        pulse = (math.sin(time.time() * 8) + 1) / 2

        animated_charge = charge + pulse * 0.15

        animated_charge = min(animated_charge, 1.0)

        self.glow.draw_glow_line(
            frame,
            start,
            end,
            color,
            animated_charge,
        )

        self.lightning.draw(
            frame,
            start,
            end,
            (255, 255, 255),
            animated_charge,
            thickness=2,
            segments=int(10 + animated_charge * 18),
        )

        self.particles.emit(
            start,
            end,
            color,
            animated_charge,
        )

        self.particles.update()

        self.particles.draw(frame)