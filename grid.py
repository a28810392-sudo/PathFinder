import tkinter as tk
import random


class Grid(tk.Canvas):
    def __init__(self, parent, rows=20, cols=25, size=28):
        super().__init__(
            parent,
            width=cols * size,
            height=rows * size,
            bg="white",
            highlightthickness=0
        )

        self.rows = rows
        self.cols = cols
        self.size = size

        self.data = [[1 for c in range(cols)] for r in range(rows)]

        self.start = (2, 2)
        self.end = (rows - 3, cols - 3)

        self.mode = "wall"
        self.cells = {}
        self.busy = False

        self.bind("<Button-1>", self.edit)
        self.bind("<B1-Motion>", self.edit)

        self.draw()

    def draw(self):
        self.delete("all")

        for r in range(self.rows):
            for c in range(self.cols):
                x = c * self.size
                y = r * self.size

                self.cells[(r, c)] = self.create_rectangle(
                    x, y,
                    x + self.size,
                    y + self.size,
                    outline="#dce1e7"
                )

        self.refresh()

    def refresh(self):
        for r in range(self.rows):
            for c in range(self.cols):
                node = (r, c)
                value = self.data[r][c]

                color = "#ffffff"

                if value == 0:
                    color = "#344054"
                elif value == 5:
                    color = "#c4a484"

                if node == self.start:
                    color = "#48a868"
                elif node == self.end:
                    color = "#e05b5b"

                self.paint(node, color)

    def paint(self, node, color):
        self.itemconfig(self.cells[node], fill=color)

    def edit(self, event):
        if self.busy:
            return

        r = event.y // self.size
        c = event.x // self.size

        if not (0 <= r < self.rows and 0 <= c < self.cols):
            return

        node = (r, c)

        if self.mode == "start":
            if node != self.end:
                self.start = node
                self.data[r][c] = 1

        elif self.mode == "end":
            if node != self.start:
                self.end = node
                self.data[r][c] = 1

        elif node not in (self.start, self.end):
            if self.mode == "wall":
                self.data[r][c] = 0

            elif self.mode == "weight":
                self.data[r][c] = 5

            elif self.mode == "erase":
                self.data[r][c] = 1

        self.refresh()

    def reset(self):
        self.data = [
            [1 for c in range(self.cols)]
            for r in range(self.rows)
        ]

        self.refresh()

    def random_walls(self):
        self.reset()

        for r in range(self.rows):
            for c in range(self.cols):
                if (r, c) not in (self.start, self.end):
                    if random.random() < 0.23:
                        self.data[r][c] = 0

        self.refresh()

    def random_weights(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if (r, c) not in (self.start, self.end):
                    if self.data[r][c] != 0:
                        self.data[r][c] = (
                            5 if random.random() < 0.25 else 1
                        )

        self.refresh()
