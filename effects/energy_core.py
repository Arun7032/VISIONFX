import cv2


class EnergyCore:

    def draw(self, frame, center, charge):

        # Radius grows with charge
        radius = int(8 + charge * 18)

        # Color changes with charge
        if charge < 0.33:
            color = (0, 255, 0)
        elif charge < 0.66:
            color = (0, 255, 255)
        else:
            color = (0, 165, 255)

        # Outer glow
        cv2.circle(
            frame,
            center,
            radius + 8,
            color,
            2,
        )

        # Solid core
        cv2.circle(
            frame,
            center,
            radius,
            color,
            -1,
        )