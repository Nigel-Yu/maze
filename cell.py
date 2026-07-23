class Cell:
    def __init__(self, r, c):
        self.top = self.bottom = self.left = self.right = True # True = wall, False = open
        self.unvisited = True # all start as unvisited
        self.r = r
        self.c = c
        
    def connected(self, dir):
        match dir:
            case 0:
                return not self.top
            case 1:
                return not self.right
            case 2:
                return not self.bottom
            case 3:
                return not self.left
            case _:
                print("Error: Invalid Direction")