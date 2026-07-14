from dataclasses import dataclass
from enum import Enum
import time

from gestures.pinch_detector import PinchEvent


# -----------------------------
# Tunable Values
# -----------------------------

CREATE_DISTANCE = 20
MAX_CHARGE_DISTANCE = 150
OVERLOAD_DISTANCE = 220

HOLD_TIME_TO_FULL = 2.5          # seconds from 80% -> 100%
OVERLOAD_TIME = 3.0              # seconds before explosion
COOLDOWN_TIME = 1.5              # seconds after explosion


class EnergyState(Enum):
    IDLE = 0
    CORE_CREATED = 1
    EXPANDING = 2
    FULL_POWER = 3
    OVERLOAD = 4
    COOLDOWN = 5


@dataclass
class EnergyData:
    state: EnergyState
    charge: float
    beam_length: float
    core_alive: bool
    exploded: bool


class EnergyEngine:

    def __init__(self):

        self.state = EnergyState.IDLE

        self.core_alive = False

        self.charge = 0.0

        self.hold_timer = 0.0
        self.overload_timer = 0.0
        self.cooldown_timer = 0.0

        self.last_update = time.time()

    # --------------------------------------------------

    def reset(self):

        self.state = EnergyState.IDLE

        self.core_alive = False

        self.charge = 0.0

        self.hold_timer = 0.0
        self.overload_timer = 0.0
        self.cooldown_timer = 0.0

    # --------------------------------------------------

    def update(self, pinch_event, distance):

        now = time.time()

        dt = now - self.last_update

        self.last_update = now

        # --------------------------------------------------
        # IDLE
        # --------------------------------------------------

        if self.state == EnergyState.IDLE:

            if pinch_event == PinchEvent.STARTED:

                self.state = EnergyState.CORE_CREATED

                self.core_alive = True

        # --------------------------------------------------
        # CORE CREATED
        # --------------------------------------------------

        if self.state == EnergyState.CORE_CREATED:

            self.state = EnergyState.EXPANDING

        # --------------------------------------------------
        # EXPANDING
        # --------------------------------------------------

        if self.state == EnergyState.EXPANDING:

            target = (distance - CREATE_DISTANCE) / (
                MAX_CHARGE_DISTANCE - CREATE_DISTANCE
            )

            target = max(0.0, min(target, 0.80))

            # Smooth charging
            self.charge += (target - self.charge) * 0.15

            # Stable zone
            if abs(distance - MAX_CHARGE_DISTANCE) < 25:

                self.hold_timer += dt

                if self.hold_timer >= HOLD_TIME_TO_FULL:

                    self.state = EnergyState.FULL_POWER

            else:

                self.hold_timer = 0

            # Cool down naturally
            if target < self.charge:

                self.charge -= dt * 0.15

        # --------------------------------------------------
        # FULL POWER
        # --------------------------------------------------

        if self.state == EnergyState.FULL_POWER:

            self.charge += dt / HOLD_TIME_TO_FULL

            self.charge = min(self.charge, 1.0)

            # Move away from stable zone
            if abs(distance - MAX_CHARGE_DISTANCE) > 40:

                self.state = EnergyState.EXPANDING

            # Enter overload
            if distance > OVERLOAD_DISTANCE:

                self.state = EnergyState.OVERLOAD

        # --------------------------------------------------
        # OVERLOAD
        # --------------------------------------------------

        if self.state == EnergyState.OVERLOAD:

            self.charge = 1.0

            self.overload_timer += dt

            # Recover if user moves back
            if distance < OVERLOAD_DISTANCE - 25:

                self.overload_timer = 0

                self.state = EnergyState.FULL_POWER

            elif self.overload_timer >= OVERLOAD_TIME:

                self.state = EnergyState.COOLDOWN

                self.core_alive = False

                self.cooldown_timer = 0

        # --------------------------------------------------
        # COOLDOWN
        # --------------------------------------------------

        if self.state == EnergyState.COOLDOWN:

            self.cooldown_timer += dt

            self.charge = max(0, self.charge - dt)

            if self.cooldown_timer >= COOLDOWN_TIME:

                self.reset()

        return EnergyData(
            state=self.state,
            charge=self.charge,
            beam_length=distance,
            core_alive=self.core_alive,
            exploded=self.state == EnergyState.COOLDOWN,
        )