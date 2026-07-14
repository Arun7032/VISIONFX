import cv2
from effects.glow import GlowRenderer
from effects.lightning import LightningBeam
from effects.particles import ParticleSystem


class EnergyBeam:

    def __init__(self):

        self.glow = GlowRenderer()
        self.lightning = LightningBeam()
        self.particles = ParticleSystem()

    def draw(
        self,
        frame,
        start,
        end,
        charge,
    ):

        if charge < 0.33:

            color = (0, 255, 0)

        elif charge < 0.66:

            color = (0, 255, 255)

        else:

            color = (0, 165, 255)

        self.glow.draw_glow_line(
            frame,
            start,
            end,
            color,
            charge,
        )

        self.lightning.draw(
            frame,
            start,
            end,
            (255, 255, 255),
            thickness=2,
        )

        self.particles.emit(
            start,
            end,
            color,
            charge,
        )

        self.particles.update()

        self.particles.draw(frame)