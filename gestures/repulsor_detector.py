class RepulsorDetector:

    def detect(self, hand_landmarks):

        # Fingers must be open
        finger_tips = [8, 12, 16, 20]

        fingers_open = True

        for tip in finger_tips:

            if (
                hand_landmarks.landmark[tip].y >
                hand_landmarks.landmark[tip - 2].y
            ):
                fingers_open = False

        # Thumb must be spread away
        thumb_tip = hand_landmarks.landmark[4]
        index_mcp = hand_landmarks.landmark[5]

        thumb_spread = abs(
            thumb_tip.x - index_mcp.x
        ) > 0.12

        return fingers_open and thumb_spread