from dataclasses import dataclass


@dataclass
class EnergyConfig:

    create_distance: int = 20

    stable_distance: int = 150

    overload_distance: int = 220

    destroy_distance: int = 15

    hold_time: float = 2.5

    overload_time: float = 3.0

    cooldown_time: float = 1.5

    distance_charge_speed: float = 0.12

    hold_charge_speed: float = 0.10

    discharge_speed: float = 0.15