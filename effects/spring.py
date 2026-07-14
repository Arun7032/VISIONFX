class SpringPoint:

    def __init__(self):

        self.x = None
        self.y = None

        self.vx = 0
        self.vy = 0

    def update(self, target):

        tx, ty = target

        if self.x is None:
            self.x = tx
            self.y = ty

        stiffness = 0.15
        damping = 0.80

        ax = (tx - self.x) * stiffness
        ay = (ty - self.y) * stiffness

        self.vx += ax
        self.vy += ay

        self.vx *= damping
        self.vy *= damping

        self.x += self.vx
        self.y += self.vy

        return (
            int(self.x),
            int(self.y),
        )