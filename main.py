from camera.camera import Camera
import cv2


def main():
    camera = Camera()

    while True:
        frame = camera.read_frame()

        if frame is None:
            break

        cv2.imshow("VisionFX", frame)

        key = cv2.waitKey(1)

        if key & 0xFF == ord('q'):
            break

    camera.release()


if __name__ == "__main__":
    main()