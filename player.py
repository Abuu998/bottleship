from uuid import uuid4 as uuid
from utils import Coords

class Player:
    total_bottles = 0
    def __init__(self, name: str) -> None:
        self.id = uuid()
        self.name = name
        self.grid = { key:["" for _ in range(4)] for key in ["A", "B", "C", "D"]  }
        self.bottles = 0
    
    def __repr__(self) -> str:
        return f"Player(name='{self.name}')"
    
    def add_to_grid(self, coords: Coords):
        if coords.letter not in self.grid:
            return "Error: Invalid Coordinates"
        
        col = self.grid[coords.letter]
        
        if coords.end < 0  or coords.end > len(col) - 1:
            return "Error: Invalid Coordinates"
        
        element_on_grid = self.grid[coords.letter][int(coords.end)]
        
        if element_on_grid:
            return f"Error: Place is occupied. {coords.letter}:{coords.end}"
            
        self.bottles += 1
        Player.total_bottles += 1
        return f"Added Ship to grid: {self.grid[coords.letter][int(coords.end)]}"



if __name__ == "__main__":
    player1 = Player("Abu")
    print(player1.grid)