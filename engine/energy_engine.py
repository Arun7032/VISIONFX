from dataclasses import dataclass
from enum import Enum

from gestures.pinch_detector import PinchEvent


CREATE_DISTANCE = 20
MAX_DISTANCE = 200


class EnergyState(Enum):
    IDLE = 0
    ACTIVE = 1
    EXPLOSION = 2


@dataclass
class EnergyData:
    state: EnergyState
    charge: float


class EnergyEngine:

    def __init__(self):

        self.state = EnergyState.IDLE
        self.charge = 0.0

    def update(self, pinch_event, distance):

        # Create energy
        if pinch_event == PinchEvent.STARTED:
            self.state = EnergyState.ACTIVE

        if self.state == EnergyState.IDLE:

            return EnergyData(
                self.state,
                0.0,
            )

        # Distance controls charge
        target = (distance - CREATE_DISTANCE) / (
            MAX_DISTANCE - CREATE_DISTANCE
        )

        target = max(0.0, min(target, 1.02))
        if target >= 1.0:
            self.charge = 1.0
        else:
            self.charge += (target - self.charge) * 0.25

        # Smooth interpolation
        # self.charge += (target - self.charge) * 0.25

        # If charge becomes zero again
        if self.charge < 0.02:

            self.state = EnergyState.IDLE

        return EnergyData(
            self.state,
            self.charge,
        )
    def reset(self):

        self.state = EnergyState.IDLE
        self.charge = 0.0