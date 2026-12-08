import random


# =====================================
# Classe Apple
# ----------Les comportement de la pomme
class Apple:
    def __init__(self, canvas_width, canvas_height, size=20):
        self.canvas_width = canvas_width
        self.canvas_height = canvas_height
        self.size = size
        self.color = "red"
        self.points = 10

        self.x = 0
        self.y = 0

        self.spawn()

    def spawn(self):
        self.x = random.randint(
            0, (self.canvas_width - self.size) // self.size
        ) * self.size

        self.y = random.randint(
            0, (self.canvas_height - self.size) // self.size
        ) * self.size

    def draw(self, canvas):
        canvas.create_oval(
            self.x,
            self.y,
            self.x + self.size,
            self.y + self.size,
            fill=self.color,
            outline=self.color
        )

    def get_position(self):
        return self.x, self.y