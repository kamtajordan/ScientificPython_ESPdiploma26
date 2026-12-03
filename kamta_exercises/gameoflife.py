
import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap

GREEN = ListedColormap(["#E0E0E0", "green"])


class GoL:

    def __init__(self, filename):
        self.field = np.loadtxt(filename).T
        self.new_field = np.zeros_like(self.field)

        self.N, self.M = self.field.shape
        self.generation = 0

    def show(self):
        plt.imshow(self.field, cmap=GREEN)
        plt.title(f"generation {self.generation}")
        plt.show()

    def check_life(self, value, nsum):

        if value == 1:
            if nsum == 2 or nsum == 3:
                return 1
            else:
                return 0
        else:
            if nsum == 3:
                return 1
            else:
                return 0

    def evolve(self):

        for i in range(1, self.N - 1):
            for j in range(1, self.M - 1):

                nsum = np.sum(
                    self.field[i-1:i+2, j-1:j+2]
                ) - self.field[i, j]

                self.new_field[i, j] = self.check_life(
                    self.field[i, j], nsum
                )

        self.field, self.new_field = self.new_field, self.field

        self.generation += 1

    def run(self, nsteps):

        for i in range(nsteps):
            self.evolve()

    def save_gif(self, filename, nsteps, fps=5):

        fig, ax = plt.subplots()
        image = ax.imshow(self.field, cmap=GREEN)

        def update(frame):

            if frame > 0:
                self.evolve()

            image.set_data(self.field)
            ax.set_title(f"generation {self.generation}")

            return [image]

        anim = animation.FuncAnimation(
            fig,
            update,
            frames=nsteps + 1,
            interval=1000 / fps
        )

        anim.save(
            filename,
            writer=animation.PillowWriter(fps=fps)
        )

        plt.close(fig)


if __name__ == "__main__":

    game = GoL("data/ships.txt")

    print("Dimensions:", game.N, game.M)

    game.show()

   
    game = GoL("data/ships.txt")
    game.save_gif("ships_v1.gif", 30, fps=5)

    print("GIF successfully created: ships_v1.gif")
