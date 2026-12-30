# Maze generator and solver

Watch a maze take shape one passage at a time, then follow a solver from the top-left corner to the bottom-right corner. Both animations run in Python with Pygame.

![A green start, a red goal and the teal trail of a wall follower exploring an 18-by-32 maze](docs/maze.png)

The teal trail shows every cell the solver has visited, including detours into dead ends.

## Run locally

Use Python 3.12 and run these commands from the repository root. A virtual environment is recommended.

```sh
python -m pip install -r requirements.txt
python main.py
```

Enter the number of rows, then columns. Try **18 rows and 32 columns** for a 640 × 360 window. Each cell is 20 pixels wide and tall.

Press **R** to start over with a new maze of the same size. The window closes after the solver reaches the goal.

## How it works

1. **Generation** uses randomized depth-first search. At each step, the generator picks an unvisited neighbor and removes the wall between the two cells. When it reaches a dead end, it follows the stack back to a cell with another way out.
2. **Solving** uses the right-hand rule. The solver starts facing east and tries to turn right, move straight, turn left, then turn around, in that order. This can take it down a branch and back before it finds the goal.

Both algorithms in [maze_engine.py](maze_engine.py) yield one cell at a time. [main.py](main.py) draws each step, and [cell.py](cell.py) stores the walls of each cell.
