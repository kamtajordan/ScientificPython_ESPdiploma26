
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

    def evolve_fast(self):

        nsum = np.zeros_like(self.field)

        nsum[1:-1, 1:-1] = (
            self.field[:-2, :-2] +
            self.field[:-2, 1:-1] +
            self.field[:-2, 2:] +
            self.field[1:-1, :-2] +
            self.field[1:-1, 2:] +
            self.field[2:, :-2] +
            self.field[2:, 1:-1] +
            self.field[2:, 2:]
        )

        center = self.field[1:-1, 1:-1]
        neighbors = nsum[1:-1, 1:-1]

        survive = (
            (center == 1) &
            ((neighbors == 2) | (neighbors == 3))
        )

        born = (
            (center == 0) &
            (neighbors == 3)
        )

        self.new_field[1:-1, 1:-1] = np.where(
            survive | born, 1, 0
        )

        self.field, self.new_field = self.new_field, self.field

        self.generation += 1

    def run(self, nsteps):

        for i in range(nsteps):
            self.evolve_fast()

    def save_gif(self, filename, nsteps, fps=5):

        fig, ax = plt.subplots()
        image = ax.imshow(self.field, cmap=GREEN)

        def update(frame):

            if frame > 0:
                self.evolve_fast()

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
    game.save_gif("ships_v3.gif", 30, fps=5)

   
