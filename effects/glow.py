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

        # -------------------------
        # Large Outer Glow
        # -------------------------

        for i in range(4, 0, -1):

            overlay = frame.copy()

            thickness = int(i * 8 + charge * 18)

            alpha = max(
                0.02,
                0.18 - i * 0.02,
            )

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

        # # -------------------------
        # # Colored Beam
        # # -------------------------

        # cv2.line(
        #     frame,
        #     start,
        #     end,
        #     color,
        #     int(4 + charge * 8),
        # )

        # # -------------------------
        # # White Hot Core
        # # -------------------------

        # cv2.line(
        #     frame,
        #     start,
        #     end,
        #     (255, 255, 255),
        #     int(2 + charge * 3),
        # )