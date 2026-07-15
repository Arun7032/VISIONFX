from dataclasses import dataclass


@dataclass
class RepulsorData:
    charge: float


class RepulsorEngine:

    def __init__(self):

        self.charge = 0.0

    def update(self, active):

        if active:

            self.charge = min(
                1.0,
                self.charge + 0.02,
            )

        else:

            self.charge = max(
                0.0,
                self.charge - 0.04,
            )

        return RepulsorData(
            self.charge,
        )