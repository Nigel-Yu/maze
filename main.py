import pygame
import sys
from maze_engine import Maze
from enum import Enum, auto

class Status(Enum):
    GENERATING = auto()
    SOLVING = auto()
    FINISHED = auto()

pygame.init()
rows = int(input("Number of Rows: "))
cols = int(input("Number of Cols: "))
cell_size = 20
clock = pygame.time.Clock()
screen = pygame.display.set_mode((cell_size * cols, cell_size * rows))
running = True
status = Status.GENERATING
fps = 120

def create_maze():
    global maze, maze_generator, current_cell, maze_solver
    maze = Maze(rows, cols)
    maze_generator = maze.generate_maze()
    maze_solver = maze.wall_follower((0,0), (rows-1, cols-1))
    current_cell = None

def draw(): 
   for row in maze.grid:
        for cell in row:
            r = cell.r
            c = cell.c
            if cell.left:
                draw_line((r, c), (r + 1, c))
            if cell.right:
                draw_line((r, c + 1), (r + 1, c + 1))
            if cell.top:
                draw_line((r, c), (r, c + 1))
            if cell.bottom:
                draw_line((r + 1, c), (r + 1, c + 1))
 
def draw_line(start, end):
    start_pixel = (start[1] * cell_size, start[0] * cell_size) # (row, col) -> (x, y)
    end_pixel = (end[1] * cell_size, end[0] * cell_size)
    pygame.draw.line(screen, "ghostwhite", start_pixel, end_pixel)

def highlight(cell, color):
    rect = pygame.Rect(cell.c * cell_size, cell.r * cell_size, cell_size, cell_size)
    pygame.draw.rect(screen, color, rect)

def del_old_path(cur):
    path = maze.solution
    start = path.index(cur)
    end = len(path) - 1 - path[::-1].index(cur)
    del path[start:end]

create_maze()
while running:
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: # runs until window is closed
            running = False
        elif event.type == pygame.KEYDOWN: # TODO: fix reset maze
            if event.key == pygame.K_r:
                print('Maze Resetting...')
                create_maze()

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
                # Uncomment to only show final path
                # if maze.solution.count(current_cell) >= 2: 
                    # del_old_path(current_cell)
            except StopIteration:
                status = Status.FINISHED
                print("Maze Solving Completed")
        case Status.FINISHED:
            # print("Cells Explored:", len(maze.solution))
            sys.exit()
    # print(status)
    screen.fill("black")
    if current_cell is not None:
        highlight(current_cell, "aqua")
    # show start & finish
    highlight(maze.grid[0][0], "chartreuse")
    highlight(maze.grid[rows-1][cols-1], "brown2")
    for cell in maze.solution:
        highlight(cell, "darkcyan")
    draw()
    pygame.display.flip()
    clock.tick(fps)