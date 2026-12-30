"""Animate maze generation and the right-hand wall follower with Pygame."""

from enum import Enum, auto

import pygame

from maze_engine import Maze


class Status(Enum):
    GENERATING = auto()
    SOLVING = auto()
    FINISHED = auto()


CELL_SIZE = 20
FPS = 120


def create_maze(rows, cols):
    maze = Maze(rows, cols)
    return maze, maze.generate_maze(), maze.wall_follower((0, 0), (rows - 1, cols - 1))


def draw_walls(screen, maze):
    for row in maze.grid:
        for cell in row:
            r = cell.r
            c = cell.c
            if cell.left:
                draw_line(screen, (r, c), (r + 1, c))
            if cell.right:
                draw_line(screen, (r, c + 1), (r + 1, c + 1))
            if cell.top:
                draw_line(screen, (r, c), (r, c + 1))
            if cell.bottom:
                draw_line(screen, (r + 1, c), (r + 1, c + 1))


def draw_line(screen, start, end):
    start_pixel = (start[1] * CELL_SIZE, start[0] * CELL_SIZE)  # (row, col) -> (x, y)
    end_pixel = (end[1] * CELL_SIZE, end[0] * CELL_SIZE)
    pygame.draw.line(screen, "ghostwhite", start_pixel, end_pixel)


def highlight(screen, cell, color):
    rect = pygame.Rect(cell.c * CELL_SIZE, cell.r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(screen, color, rect)


def main():
    pygame.init()
    rows = int(input("Number of Rows: "))
    cols = int(input("Number of Columns: "))
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((CELL_SIZE * cols, CELL_SIZE * rows))
    running = True
    status = Status.GENERATING
    maze, maze_generator, maze_solver = create_maze(rows, cols)
    current_cell = None
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                print("Maze Resetting...")
                maze, maze_generator, maze_solver = create_maze(rows, cols)
                status = Status.GENERATING

        match status:
            case Status.GENERATING:
                try:
                    current_cell = next(maze_generator)
                except StopIteration:
                    status = Status.SOLVING
                    print("Maze Generation Completed")
            case Status.SOLVING:
                try:
                    current_cell = next(maze_solver)
                except StopIteration:
                    status = Status.FINISHED
                    print("Maze Solving Completed")
            case Status.FINISHED:
                break
        screen.fill("black")
        if current_cell is not None:
            highlight(screen, current_cell, "aqua")
        # show start & finish
        highlight(screen, maze.grid[0][0], "chartreuse")
        highlight(screen, maze.grid[rows - 1][cols - 1], "brown2")
        for cell in maze.solution:
            highlight(screen, cell, "darkcyan")
        draw_walls(screen, maze)
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()


if __name__ == "__main__":
    main()
