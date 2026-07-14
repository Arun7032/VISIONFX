from enum import Enum

from tracking.landmark_utils import landmark_to_pixel, distance


class PinchEvent(Enum):
    NONE = 0
    STARTED = 1
    HOLDING = 2
    RELEASED = 3


class PinchDetector:

    def __init__(self, threshold=35):
        self.threshold = threshold
        self.previous_pinching = False

    def detect(self, hand_landmarks, frame_width, frame_height):

        thumb_tip = landmark_to_pixel(
            hand_landmarks.landmark[4],
            frame_width,
            frame_height,
        )

        index_tip = landmark_to_pixel(
            hand_landmarks.landmark[8],
            frame_width,
            frame_height,
        )

        pinch_distance = distance(
            thumb_tip,
            index_tip,
        )

        is_pinching = pinch_distance < self.threshold

        # -----------------------------
        # Detect pinch event
        # -----------------------------

        if is_pinching and not self.previous_pinching:
            event = PinchEvent.STARTED

        elif is_pinching and self.previous_pinching:
            event = PinchEvent.HOLDING

        elif not is_pinching and self.previous_pinching:
            event = PinchEvent.RELEASED

        else:
            event = PinchEvent.NONE

        self.previous_pinching = is_pinching

        return (
            event,
            is_pinching,
            thumb_tip,
            index_tip,
            pinch_distance,
        )