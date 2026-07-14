import cv2


class GlowRenderer:

    def draw_glow_line(
        self,
        frame,
        start,
        end,
        color,
        charge,
    ):

        # Outer glow
        for i in range(5, 0, -1):

            thickness = int(i * 6 + charge * 10)

            alpha = 0.08

            overlay = frame.copy()

            cv2.line(
                overlay,
                start,
                end,
                color,
                thickness,
            )

            cv2.addWeighted(
                overlay,
                alpha,
                frame,
                1 - alpha,
                0,
                frame,
            )

        # Main beam
        cv2.line(
            frame,
            start,
            end,
            (255, 255, 255),
            int(2 + charge * 4),
        )