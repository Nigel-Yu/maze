from cell import Cell
import random
import bidict as bd

class Maze:
  grid = [0][0]
  solution = []
  def __init__(self, num_rows, num_cols):
    self.num_rows = num_rows
    self.num_cols = num_cols 
    Maze.grid = [[Cell(r, c) for c in range(num_cols)] for r in range(num_rows)]

  def _inBounds(self, r, c):
    return (0 <= r < self.num_rows) and (0 <= c < self.num_cols) 
 
  # Randomized Depth-First Search Maze Generation / Recursive Backtracker
  def _carve(self, start):
    start.unvisited = False
    stack = [start] # Last In, First Out

    while stack:
      cur = stack[-1]
      unvisited_neighbors = []
      for (dr, dc) in [(0, 1), (0, -1), (1, 0), (-1, 0)]: # checks 4 four neighbors
        pr = cur.r + dr # r prime
        pc = cur.c + dc # c prime
        if self._inBounds(pr, pc) and Maze.grid[pr][pc].unvisited:
          unvisited_neighbors.append((pr, pc))
      if unvisited_neighbors:
        nr, nc = random.choice(unvisited_neighbors) # "new" row/col
        next_cell = Maze.grid[nr][nc]
        
        # knock down walls
        if nr > cur.r: # new cell below
          cur.bottom = next_cell.top = False
        elif nr < cur.r: # new cell on top
          cur.top = next_cell.bottom = False
        elif nc > cur.c: # new cell on right
          cur.right = next_cell.left = False
        elif nc < cur.c: # new cell on left
          cur.left = next_cell.right = False

        next_cell.unvisited = False
        stack.append(next_cell)
      else:
        stack.pop()
      
      yield cur # returns current cell, saves progress
      
  def reset_maze(self):
    Maze.grid = [[Cell(r, c) for c in range(self.num_cols)] for r in range(self.num_rows)]

  def generate_maze(self):
    return self._carve(Maze.grid[0][0])
  
  # SOLVERS (gets progressively more complex)
  # Right Wall Follower: checks surrounding walls for first open path in the order right -> s
  def wall_follower(self, start, end):
    cur = self.get_cell(start)
    target = self.get_cell(end)
    dir = 1 # start facing right
    while cur != target:
      if self.next_cell_valid(cur, dir, 1):
        dir = dir + 1 
      elif self.next_cell_valid(cur,dir, 0):
        pass
      elif self.next_cell_valid(cur, dir, 3):
        dir = dir + 3
      elif self.next_cell_valid(cur, dir, 2):
        dir = dir + 2
      else:
        print("Error: Stuck. No paths found.")
      dir = dir % 4
      cur = self.next_cell(cur, dir)
      self.solution.append(cur)
      print(cur.r, cur.c)
      yield cur

  def next_cell_valid(self, cur, dir, turns):
    return cur.connected((dir + turns) % 4) #and self.next_cell(cur, dir) not in self.solution

  def next_cell(self, cur, dir):
    if dir == 0:
      return self.grid[cur.r - 1][cur.c]
    if dir == 1:
      return self.grid[cur.r][cur.c + 1]
    if dir == 2:
      return self.grid[cur.r + 1][cur.c] 
    if dir == 3:
      return self.grid[cur.r][cur.c - 1]
    print("Error: Invalid direction.")
  
  # HELPER METHODS
  def get_cell(self, pos):
    r, c = pos
    return self.grid[r][c]
  
  def next_cell_valid_index(self, cur, dir):
    try:
      self.next_cell(cur, dir)
    except IndexError:
      return False
    return True