import math
import time

from effects.glow import GlowRenderer
from effects.lightning import LightningBeam
from effects.particles import ParticleSystem
from effects.spring import SpringPoint

from engine.power import Power


class EnergyBeam:

    def __init__(self):

        self.glow = GlowRenderer()
        self.lightning = LightningBeam()
        self.particles = ParticleSystem()

        self.spring_start = SpringPoint()
        self.spring_end = SpringPoint()

    def draw(self, frame, start, end, charge, power):

        # Smooth the endpoints
        start = self.spring_start.update(start)
        end = self.spring_end.update(end)

        # ----------------------------------
        # Beam color based on charge and power
        # ----------------------------------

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

        else:   # DARK

            color = (180,0,180)

        # ----------------------------------
        # Pulse Animation
        # ----------------------------------

        pulse = (math.sin(time.time() * 8.0) + 1.0) / 2.0

        animated_charge = min(
            charge + pulse * 0.15,
            1.0,
        )

        # ----------------------------------
        # Glow
        # ----------------------------------

        self.glow.draw_glow_line(
            frame,
            start,
            end,
            color,
            animated_charge,
        )

        # ----------------------------------
        # Lightning
        # ----------------------------------

        self.lightning.draw(
            frame,
            start,
            end,
            (255, 255, 255),
            animated_charge,
            thickness=2,
            segments=int(10 + animated_charge * 18),
        )

        # ----------------------------------
        # Particles
        # ----------------------------------

        self.particles.emit(
            start,
            end,
            color,
            animated_charge,
        )

        self.particles.update()
        self.particles.draw(frame)