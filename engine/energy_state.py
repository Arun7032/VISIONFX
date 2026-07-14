from enum import Enum, auto


class EnergyState(Enum):
    IDLE = auto()

    CORE_CREATED = auto()

    EXPANDING = auto()

    CHARGING = auto()

    FULL_POWER = auto()

    OVERLOAD = auto()

    EXPLODING = auto()

    COOLDOWN = auto()