from uuid import uuid4 as uuid
from utils import Coords
from bottle import Bottle
from typing import Union, Dict, Literal

class Player:
    total_bottles = 0
    def __init__(self, name: str) -> None:
        self.id = uuid()
        self.name = name
        self.__grid: Dict[str, Dict[int, Union[Bottle, Literal['X'], None]]] = { char: { i: None for i in [1, 2, 3, 4] } for char in ['A', 'B', 'C', 'D'] }
        self.bottles = 0
    
    def __repr__(self) -> str:
        return f"Player(name='{self.name}')"
    
    def get_grid(self):
        return self.__grid
    
    def add_bottle_to_grid(self, coords: Coords, bottle: Bottle):
        """
        This will add player's bottle on his/her grid to place it strategicaly for the battle.
        Each player is allowed 6 bottles.
        """
        if coords.letter not in self.__grid:
            return "Error: Invalid Coordinates"
        
        col = self.__grid[coords.letter]
        
        if coords.end < 0  or coords.end > len(col) - 1:
            return "Error: Invalid Coordinates"
        
        element_on_grid = col[coords.end]
        
        if element_on_grid:
            return f"Error: Place is occupied. {coords.letter}:{coords.end}"
        
        if self.bottles == 6:
            return "Maximum number of bootles reached"
        
        
        col[coords.end] = bottle
        self.bottles += 1
        Player.total_bottles += 1
        return f"Added Ship to grid: {col[coords.end]}"



if __name__ == "__main__":
    player1 = Player("Abu")
    print(player1.get_grid())