class ForwardPunchDetector:

    def __init__(self):

        self.previous_z = None

        # Lower = easier to trigger
        self.threshold = 0.0000001

    # def detect(self, hand_landmarks):

    #     wrist = hand_landmarks.landmark[0]

    #     current_z = wrist.z

    #     if self.previous_z is None:

    #         self.previous_z = current_z
    #         return False

    #     velocity = self.previous_z - current_z

    #     self.previous_z = current_z

    #     return velocity > self.threshold
    def detect(self, hand_landmarks):

        wrist = hand_landmarks.landmark[0]

        current_z = wrist.z

        if self.previous_z is None:
            self.previous_z = current_z
            return False

        delta = self.previous_z - current_z

        self.previous_z = current_z

        # Ignore tiny camera noise
        if delta < 0.0000001:
            return False

        return True