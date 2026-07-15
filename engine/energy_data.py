from dataclasses import dataclass

from engine.energy_state import EnergyState


@dataclass
class EnergyData:

    state: EnergyState

    charge: float

    beam_length: float

    overload_progress: float = 0.0

    explosion_progress: float = 0.0