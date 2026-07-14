import time
import cv2


class FPSCounter:
    """Calculates and displays frames per second."""

    def __init__(self):
        self.prev_time = time.time()
        self.fps = 0

    def update(self):
        current_time = time.time()
        self.fps = 1 / (current_time - self.prev_time)
        self.prev_time = current_time

    def draw(self, frame):
        cv2.putText(
            frame,
            f"FPS: {int(self.fps)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
        )