import cv2


class Camera:
    """Handles webcam operations."""

    def __init__(self, camera_index: int = 0):
        self.cap = cv2.VideoCapture(camera_index)

        if not self.cap.isOpened():
            raise RuntimeError("Could not open webcam.")

    def read_frame(self):
        """Read a frame from the webcam."""

        success, frame = self.cap.read()

        if not success:
            return None

        # Mirror effect
        frame = cv2.flip(frame, 1)

        return frame

    def release(self):
        """Release webcam resources."""

        self.cap.release()
        cv2.destroyAllWindows()