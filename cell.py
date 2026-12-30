class Cell:
    """A grid cell with four walls, initially closed."""

    def __init__(self, r, c):
        self.top = self.bottom = self.left = self.right = (
            True  # True = wall, False = open
        )
        self.unvisited = True
        self.r = r
        self.c = c

    def connected(self, direction):
        """Check for an opening, with directions numbered clockwise from north."""
        match direction:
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
