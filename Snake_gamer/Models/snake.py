





# =====================================
# Classe Snake
#-- Les comportement du serpent


class Snake:
    def __init__(self):
        self.size = 20
        self.color = "green"
        self.direction = "RIGHT"
        self.speed = 100

        self.body = [
            (100, 100),
            (80, 100),
            (60, 100)
        ]

        self.length = len(self.body)

    def move(self):
        head_x, head_y = self.body[0]

        if self.direction == "UP":
            head_y -= self.size

        elif self.direction == "DOWN":
            head_y += self.size

        elif self.direction == "LEFT":
            head_x -= self.size

        elif self.direction == "RIGHT":
            head_x += self.size

        new_head = (head_x, head_y)

        self.body.insert(0, new_head)
        self.body.pop()

    def grow(self):
        self.body.append(self.body[-1])
        self.length += 1

    def change_direction(self, direction):

        if direction == "UP" and self.direction != "DOWN":
            self.direction = direction

        elif direction == "DOWN" and self.direction != "UP":
            self.direction = direction

        elif direction == "LEFT" and self.direction != "RIGHT":
            self.direction = direction

        elif direction == "RIGHT" and self.direction != "LEFT":
            self.direction = direction

    def get_head(self):
        return self.body[0]

    def collide_self(self):
        head = self.body[0]
        return head in self.body[1:]

    def draw(self, canvas):
        for segment in self.body:
            x, y = segment

            canvas.create_oval(
                x,
                y,
                x + self.size,
                y + self.size,
                fill=self.color,
                outline="black"
            )