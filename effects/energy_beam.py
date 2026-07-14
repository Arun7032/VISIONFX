import cv2


class EnergyBeam:
    """
    Draws an energy beam between two points.
    """

    def draw(self, frame, start_point, end_point, charge):

        # Thickness grows with charge
        thickness = int(2 + charge * 10)

        # Color changes based on charge
        if charge < 0.33:
            color = (0, 255, 0)        # Green
        elif charge < 0.66:
            color = (0, 255, 255)      # Yellow
        else:
            color = (0, 165, 255)      # Orange

        cv2.line(
            frame,
            start_point,
            end_point,
            color,
            thickness,
        )