from camera.camera import Camera
from camera.fps import FPSCounter
from tracking.hand_tracker import HandTracker
from gestures.pinch_detector import PinchDetector
from engine.energy_engine import EnergyEngine
from effects.energy_beam import EnergyBeam

# from effects.energy_core import EnergyCore
from effects.energy_orb import EnergyOrb

from tracking.landmark_utils import midpoint
from effects.camera_shake import CameraShake
from engine.energy_engine import EnergyState

import cv2


def main():

    camera = Camera()
    fps = FPSCounter()
    tracker = HandTracker()
    pinch = PinchDetector()
    energy_engine = EnergyEngine()
    beam = EnergyBeam()
    # core = EnergyCore()
    orb = EnergyOrb()

    shake = CameraShake()

    while True:

        frame = camera.read_frame()

        if frame is None:
            break

        fps.update()

        results = tracker.process(frame)

        frame_height, frame_width = frame.shape[:2]

        # Default values every frame
        pinch_event = None
        is_pinching = False
        pinch_distance = 9999
        thumb = None
        index = None

        if results.multi_hand_landmarks:

            hand_landmarks = results.multi_hand_landmarks[0]

            (
                pinch_event,
                is_pinching,
                thumb,
                index,
                pinch_distance,
            ) = pinch.detect(
                hand_landmarks,
                frame_width,
                frame_height,
            )

            cv2.circle(frame, thumb, 8, (0, 255, 0), -1)
            cv2.circle(frame, index, 8, (0, 255, 0), -1)

            cv2.line(frame, thumb, index, (255, 255, 0), 2)

            cv2.putText(
                frame,
                f"Distance : {int(pinch_distance)}",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )

        hands = tracker.draw(frame, results)

        energy = energy_engine.update(
                                        pinch_event,
                                        pinch_distance,
                                    )

# Draw beam

        if energy.core_alive and thumb is not None and index is not None:

            beam.draw(
                frame,
                thumb,
                index,
                energy.charge,
            )

            center = midpoint(
                thumb,
                index,
            )

            # core.draw(
            #     frame,
            #     center,
            #     energy.charge,
            # )

            orb.update(center)
            orb.draw(
                frame,
                energy.charge,
            )

# Charge

        cv2.putText(
            frame,
            f"Charge : {int(energy.charge * 100)}%",
            (20, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2,
        )

# State

        cv2.putText(
            frame,
            f"State : {energy.state.name}",
            (20, 200),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2,
        )

        if energy.state.name == "OVERLOAD":

            cv2.putText(
                frame,
                "!!! OVERLOAD !!!",
                (20, 280),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3,
            )
        
        if energy.state == EnergyState.OVERLOAD:

            cv2.putText(
                frame,
                "OVERLOAD!",
                (20, 280),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3,
            )


# FPS

        fps.draw(frame)

        cv2.putText(
            frame,
            f"Hands : {hands}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 0, 0),
            2,
        )

        shake_charge = energy.charge

        if energy.state == EnergyState.OVERLOAD:
            shake_charge = 1.2

        frame = shake.apply(
            frame,
            shake_charge,
        )

        cv2.imshow("VisionFX", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()


if __name__ == "__main__":
    main()