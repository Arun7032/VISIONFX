from camera.camera import Camera
from camera.fps import FPSCounter
import cv2
from tracking.hand_tracker import HandTracker


def main():
    camera = Camera()
    fps = FPSCounter()
    tracker = HandTracker()

    while True:
        frame = camera.read_frame()

        if frame is None:
            break

        fps.update()

        results = tracker.process(frame)
        hands = tracker.draw(frame, results)

        fps.draw(frame)

        cv2.putText(
            frame,
            f"Hands: {hands}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 0, 0),
            2,
        )

        cv2.imshow("VisionFX", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()


if __name__ == "__main__":
    main()

