import tkinter as tk
import random

from Models.apple import Apple
from Models.snake import Snake







# =====================================
# Classe SnakeGame
# -----------------Les comportement du jeu (classe principale)
class SnakeGame:

    def __init__(self):

#-----initialisation de la fenêtre du jeu
        self.width = 800  
        self.height = 600

        self.root = tk.Tk() #---appel des méthodes de la classe Tkinter pour créer la fenêtre du jeu
        self.root.title("Snake Game")

        self.score = 0
        self.running = True  #---maintenir l'état du jeu (en cours ou terminé)

#-----initialisation du canvas 
        self.canvas = tk.Canvas(
            self.root,
            width=self.width,
            height=self.height,
            bg="black"
        )

        self.canvas.pack() #-----affichage du canvas


#-----initialisation du score
        self.score_label = tk.Label(
            self.root,
            text=f"Score : {self.score}",
            font=("Arial", 14)
        )

        self.score_label.pack() #-----affichage du score

        self.snake = Snake()  #----------appal de la classe Snake pour créer le serpent
        self.apple = Apple(self.width, self.height) #-----appel de la classe Apple pour créer la pomme

#-------configuration des touches de direction pour le serpent avec les flèches du clavier
        self.root.bind("<Up>", lambda e: self.snake.change_direction("UP"))
        self.root.bind("<Down>", lambda e: self.snake.change_direction("DOWN"))
        self.root.bind("<Left>", lambda e: self.snake.change_direction("LEFT"))
        self.root.bind("<Right>", lambda e: self.snake.change_direction("RIGHT"))

#---------configuration des touches de direction pour le serpent avec ZQSD
        # ZQSD
        self.root.bind("z", lambda e: self.snake.change_direction("UP"))
        self.root.bind("s", lambda e: self.snake.change_direction("DOWN"))
        self.root.bind("q", lambda e: self.snake.change_direction("LEFT"))
        self.root.bind("d", lambda e: self.snake.change_direction("RIGHT"))

    def start_game(self):
        self.update_game()
        self.root.mainloop()

    def draw(self):

        self.canvas.delete("all")

        self.apple.draw(self.canvas)
        self.snake.draw(self.canvas)

    def eat_apple(self):

        head_x, head_y = self.snake.get_head()

        if (head_x, head_y) == self.apple.get_position():

            self.score += self.apple.points

            self.score_label.config(
                text=f"Score : {self.score}"
            )

            self.snake.grow()
            self.apple.spawn()

            return True

        return False

    def check_collision(self):

        head_x, head_y = self.snake.get_head()

        # Collision mur
        if (
            head_x < 0
            or head_x >= self.width
            or head_y < 0
            or head_y >= self.height
        ):
            return True

        # Collision avec lui-même
        if self.snake.collide_self():
            return True

        return False

    def update_game(self):

        if not self.running:
            return

        self.snake.move()

        self.eat_apple()

        if self.check_collision():
            self.game_over()
            return

        self.draw()

        self.root.after(
            self.snake.speed,
            self.update_game
        )

    def restart(self):
        self.score = 0

        self.snake = Snake()
        self.apple = Apple(self.width, self.height)

        self.running = True

        self.update_game()

    def game_over(self):

        self.running = False

        self.canvas.delete("all")

        self.canvas.create_text(
            self.width // 2,
            self.height // 2,
            text="GAME OVER",
            fill="red",
            font=("Arial", 32, "bold")
        )

        self.canvas.create_text(
            self.width // 2,
            self.height // 2 + 50,
            text=f"Score : {self.score}",
            fill="white",
            font=("Arial", 18)
        )

    def quit_game(self):
        self.root.destroy()


# =====================================
# Programme principal
# =====================================
if __name__ == "__main__":

    game = SnakeGame()
    game.start_game()