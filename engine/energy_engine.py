from dataclasses import dataclass
from enum import Enum

from gestures.pinch_detector import PinchEvent


class EnergyState(Enum):
    IDLE = 0
    CORE_CREATED = 1
    EXPANDING = 2
    FULL_POWER = 3
    EXPLODED = 4


@dataclass
class EnergyData:
    state: EnergyState
    charge: float
    beam_length: float
    core_alive: bool
    exploded: bool


class EnergyEngine:

    def __init__(self):

        # Tunable values
        self.create_distance = 20
        self.max_distance = 150
        self.explode_distance = 220

        self.core_alive = False
        self.state = EnergyState.IDLE

    def update(self, pinch_event, distance):

        # --------------------------------------------------
        # Create energy core
        # --------------------------------------------------

        if pinch_event == PinchEvent.STARTED:
            self.core_alive = True
            self.state = EnergyState.CORE_CREATED

        # --------------------------------------------------
        # No energy yet
        # --------------------------------------------------

        if not self.core_alive:

            return EnergyData(
                state=EnergyState.IDLE,
                charge=0.0,
                beam_length=0,
                core_alive=False,
                exploded=False,
            )

        # --------------------------------------------------
        # Explosion
        # --------------------------------------------------

        if distance >= self.explode_distance:

            self.core_alive = False
            self.state = EnergyState.EXPLODED

            return EnergyData(
                state=self.state,
                charge=1.0,
                beam_length=distance,
                core_alive=False,
                exploded=True,
            )

        # --------------------------------------------------
        # Distance -> Charge (0 → 80%)
        # --------------------------------------------------

        charge = (distance - self.create_distance) / (
            self.max_distance - self.create_distance
        )

        charge = max(0.0, min(charge, 0.8))

        # --------------------------------------------------
        # Beam length
        # --------------------------------------------------

        beam_length = max(0, distance)

        self.state = EnergyState.EXPANDING

        return EnergyData(
            state=self.state,
            charge=charge,
            beam_length=beam_length,
            core_alive=True,
            exploded=False,
        )   