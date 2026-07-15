import cv2


class EnergyProjectile:

    def __init__(self):

        self.active = False

        self.x = 0.0
        self.y = 0.0

        self.vx = 0.0
        self.vy = 0.0

        self.radius = 12

        self.color = (0, 255, 255)

        self.scale = 1.0

        self.trail = []

    def launch(self, start, target):

        self.active = True

        self.x = start[0]
        self.y = start[1]

        dx = target[0] - start[0]
        dy = target[1] - start[1]

        length = (dx * dx + dy * dy) ** 0.5

        if length == 0:
            length = 1

        speed = 25

        self.vx = dx / length * speed
        self.vy = dy / length * speed

    def update(self, frame_width, frame_height):

        if not self.active:
            return False

        self.x += self.vx
        self.y += self.vy

        self.scale += 0.03

        self.trail.append(
            (int(self.x), int(self.y))
        )

        if len(self.trail) > 20:
            self.trail.pop(0)

        margin = 80

        if (
            self.x < margin
            or self.x > frame_width - margin
            or self.y < margin
            or self.y > frame_height - margin
        ):
            self.active = False
            self.trail.clear()
            return True

        return False

    def draw(self, frame):

        if not self.active:
            return
        
        # -------------------------
        # Plasma Trail
        # -------------------------

        for i, point in enumerate(self.trail):

            alpha = (i + 1) / len(self.trail)

            r = max(
                2,
                int(self.radius * self.scale * alpha * 0.6),
            )

            cv2.circle(
                frame,
                point,
                r,
                (255, 180, 50),
                -1,
            )

        overlay = frame.copy()

        cv2.circle(
            overlay,
            (int(self.x), int(self.y)),
            int(self.radius * self.scale) + 10,
            self.color,
            -1,
        )

        cv2.addWeighted(
            overlay,
            0.20,
            frame,
            0.80,
            0,
            frame,
        )

        cv2.circle(
            frame,
            (int(self.x), int(self.y)),
            int(self.radius * self.scale),
            self.color,
            -1,
        )

        cv2.circle(
            frame,
            (int(self.x), int(self.y)),
            max(3, int(self.radius * self.scale * 0.5)) // 2,
            (255, 255, 255),
            -1,
        )