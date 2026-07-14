import math
from typing import Tuple

import cv2


def landmark_to_pixel(landmark, frame_width: int, frame_height: int) -> Tuple[int, int]:
    """
    Convert a normalized MediaPipe landmark to pixel coordinates.
    """
    x = int(landmark.x * frame_width)
    y = int(landmark.y * frame_height)
    return x, y


def distance(point1: Tuple[int, int], point2: Tuple[int, int]) -> float:
    """
    Calculate Euclidean distance between two points.
    """
    return math.hypot(point2[0] - point1[0], point2[1] - point1[1])


def midpoint(point1: Tuple[int, int], point2: Tuple[int, int]) -> Tuple[int, int]:
    """
    Return the midpoint between two points.
    """
    return (
        (point1[0] + point2[0]) // 2,
        (point1[1] + point2[1]) // 2,
    )


def draw_point(frame, point: Tuple[int, int], color=(0, 255, 255), radius=6):
    """
    Draw a highlighted point.
    """
    cv2.circle(frame, point, radius, color, -1)