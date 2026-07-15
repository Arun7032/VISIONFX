class OpenPalmDetector:

    def detect(self, hand_landmarks):

        tips = [8, 12, 16, 20]

        fingers = 0

        for tip in tips:

            if (
                hand_landmarks.landmark[tip].y
                <
                hand_landmarks.landmark[tip - 2].y
            ):
                fingers += 1

        thumb = (
            hand_landmarks.landmark[4].x
            >
            hand_landmarks.landmark[3].x
        )

        if thumb:
            fingers += 1

        return fingers >= 5