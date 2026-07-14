import random


class CameraShake:

    def apply(self, frame, charge):

        if charge < 0.80:
            return frame

        import cv2
        import numpy as np
        import random

        intensity = (charge - 0.80) / 0.20

        strength = int(1 + intensity * 12)

        dx = random.randint(-strength, strength)
        dy = random.randint(-strength, strength)

        h, w = frame.shape[:2]

        matrix = np.float32([
            [1, 0, dx],
            [0, 1, dy],
        ])

        return cv2.warpAffine(
            frame,
            matrix,
            (w, h),
        )