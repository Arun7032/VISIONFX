import random


class CameraShake:

    def apply(self, frame, charge):

        if charge < 0.8:
            return frame

        strength = int((charge - 0.8) * 40)

        dx = random.randint(-strength, strength)
        dy = random.randint(-strength, strength)

        h, w = frame.shape[:2]

        matrix = [[1, 0, dx],
                  [0, 1, dy]]

        import cv2
        import numpy as np

        matrix = np.float32(matrix)

        return cv2.warpAffine(
            frame,
            matrix,
            (w, h),
        )