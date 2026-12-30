import random

from cell import Cell


class Maze:
    """A rectangular grid of cells and the route taken by the solver."""

    def __init__(self, num_rows, num_cols):
        self.solution = []
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.reset_maze()

    def _in_bounds(self, r, c):
        return (0 <= r < self.num_rows) and (0 <= c < self.num_cols)

    def _carve(self, start):
        """Carve passages with randomized depth-first search, yielding each step."""
        start.unvisited = False
        stack = [start]

        while stack:
            current = stack[-1]
            unvisited_neighbors = []
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                neighbor_row = current.r + dr
                neighbor_col = current.c + dc
                if (
                    self._in_bounds(neighbor_row, neighbor_col)
                    and self.grid[neighbor_row][neighbor_col].unvisited
                ):
                    unvisited_neighbors.append((neighbor_row, neighbor_col))
            if unvisited_neighbors:
                next_row, next_col = random.choice(unvisited_neighbors)
                next_cell = self.grid[next_row][next_col]

                # knock down walls
                if next_row > current.r:  # new cell below
                    current.bottom = next_cell.top = False
                elif next_row < current.r:  # new cell on top
                    current.top = next_cell.bottom = False
                elif next_col > current.c:  # new cell on right
                    current.right = next_cell.left = False
                elif next_col < current.c:  # new cell on left
                    current.left = next_cell.right = False

                next_cell.unvisited = False
                stack.append(next_cell)
            else:
                stack.pop()

            yield current

    def reset_maze(self):
        self.grid = [
            [Cell(r, c) for c in range(self.num_cols)] for r in range(self.num_rows)
        ]

    def generate_maze(self):
        return self._carve(self.grid[0][0])

    def wall_follower(self, start, end):
        """Prefer right, straight, left, then back, starting facing east."""
        current = self.get_cell(start)
        target = self.get_cell(end)
        direction = 1  # start facing right
        while current != target:
            for turns in (1, 0, 3, 2):
                if self.next_cell_valid(current, direction, turns):
                    direction = (direction + turns) % 4
                    break
            current = self.next_cell(current, direction)
            self.solution.append(current)
            yield current

    def next_cell_valid(self, current, direction, turns):
        return current.connected((direction + turns) % 4)

    def next_cell(self, current, direction):
        if direction == 0:
            return self.grid[current.r - 1][current.c]
        if direction == 1:
            return self.grid[current.r][current.c + 1]
        if direction == 2:
            return self.grid[current.r + 1][current.c]
        if direction == 3:
            return self.grid[current.r][current.c - 1]
        print("Error: Invalid direction.")

    def get_cell(self, pos):
        r, c = pos
        return self.grid[r][c]
