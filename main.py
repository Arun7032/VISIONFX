from camera.camera import Camera
from camera.fps import FPSCounter

from tracking.hand_tracker import HandTracker
from tracking.landmark_utils import midpoint

from gestures.pinch_detector import PinchDetector

from engine.energy_engine import EnergyEngine, EnergyState

from effects.energy_beam import EnergyBeam
from effects.energy_orb import EnergyOrb
from gestures.forward_punch import ForwardPunchDetector
from effects.energy_projectile import EnergyProjectile

from effects.explosion import Explosion

from engine.power import Power

import cv2


def main():

    camera = Camera()
    fps = FPSCounter()

    tracker = HandTracker()
    pinch = PinchDetector()

    energy_engine = EnergyEngine()

    beam = EnergyBeam()
    orb = EnergyOrb()
    projectile = EnergyProjectile()

    current_power = Power.PLASMA

    explosion = Explosion()

    punch = ForwardPunchDetector()

    while True:

        frame = camera.read_frame()

        if frame is None:
            break

        fps.update()

        results = tracker.process(frame)

        frame_height, frame_width = frame.shape[:2]

        pinch_event = None
        pinch_distance = 9999

        thumb = None
        index = None
        punch_detected = False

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

            punch_detected = punch.detect(hand_landmarks)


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

        # -----------------------------
        # Draw Beam & Orb
        # -----------------------------

        cv2.putText(
                frame,
                f"Choose Power : {current_power.name}",
                (20, 240),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2,
            )

        if (
            energy.state == EnergyState.ACTIVE
            and not projectile.active
            and thumb is not None
            and index is not None
        ):
            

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

            orb.update(center)

            orb.draw(
                frame,
                energy.charge,
            )

        # if (
        #     punch_detected
        #     and energy.charge > 0.95
        #     and not projectile.active
        # ):

        if (
            punch_detected
            and energy.charge >= 1.0
            and not projectile.active
            and thumb is not None
            and index is not None
        ):

            center = midpoint(
                thumb,
                index,
            )

            dx = index[0] - thumb[0]
            dy = index[1] - thumb[1]

            length = (dx * dx + dy * dy) ** 0.5

            if length == 0:
                length = 1

            target = (
                int(center[0] + dx / length * 500),
                int(center[1] + dy / length * 500),
            )

            projectile.launch(
                center,
                target,
            )

        # -----------------------------
        # UI
        # -----------------------------

        cv2.putText(
            frame,
            f"Charge : {int(energy.charge * 100)}%",
            (20, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2,
        )

        cv2.putText(
            frame,
            f"State : {energy.state.name}",
            (20, 200),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2,
        )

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

        finished = projectile.update(
            frame.shape[1],
            frame.shape[0],
        )

        projectile.draw(frame)

        if finished:

            print("EXPLOSION TRIGGERED")

            explosion.trigger(
                (
                    int(projectile.x),
                    int(projectile.y),
                )
            )

            energy_engine.reset()

        explosion.update()
        explosion.draw(frame)

        cv2.imshow("VisionFX", frame)

        # if cv2.waitKey(1) & 0xFF == ord("q"):
        #     break
        key = cv2.waitKey(1) & 0xFF

        if key == ord("1"):
            current_power = Power.PLASMA

        elif key == ord("2"):
            current_power = Power.FIRE

        elif key == ord("3"):
            current_power = Power.ICE

        elif key == ord("4"):
            current_power = Power.LIGHTNING

        elif key == ord("5"):
            current_power = Power.DARK

        elif key == ord("q"):
            break

    camera.release()


if __name__ == "__main__":
    main()