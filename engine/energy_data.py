from dataclasses import dataclass

from engine.energy_state import EnergyState


@dataclass
class EnergyData:

    state: EnergyState

    charge: float

    beam_length: float

    core_alive: bool

    exploded: bool

    overload_progress: float