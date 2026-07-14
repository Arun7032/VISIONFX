import time


class ChargeEngine:
    """
    Handles charging while a gesture is active.
    """

    def __init__(self, max_charge_time=5.0):
        self.max_charge_time = max_charge_time

        self.is_charging = False
        self.start_time = None
        self.charge = 0.0

    def update(self, active: bool):
        """
        Update charging state.

        active=True means the gesture is currently active.
        """

        if active:

            if not self.is_charging:
                self.start_time = time.time()
                self.is_charging = True

            elapsed = time.time() - self.start_time

            self.charge = min(
                elapsed / self.max_charge_time,
                1.0,
            )

        else:
            self.is_charging = False
            self.start_time = None
            self.charge = 0.0

        return self.charge
        