from typing import Literal
# from enum import Enum


# class CoordsLetterType(Enum):
#     A = 'A'
#     B = 'B'
#     C = 'C'
#     D = 'D'

# class CoordsEndType(Enum):
#     ONE = 1
#     TWO = 2
#     THREE = 3
#     FOUR = 4

# class CoordsType(Enum):
#     A1 = [CoordsLetterType.A, CoordsEndType.1]
#     B = 'B'
#     C = 'C'
#     D = 'D'



class Coords:
    def __init__(
        self, 
        coords:
            Literal[
            'A:1', 'A:2', 'A:3', 'A:4',
            'B:1', 'B:2', 'B:3', 'B:4',
            'C:1', 'C:2', 'C:3', 'C:4',
            'D:1', 'D:2', 'D:3', 'D:4',
            ]
    ) -> None:
        __coords = coords.split(':')
        self.letter = __coords[0]
        self.end  = int(__coords[1])
    
    def __repr__(self) -> str:
        return f"Coords(start='{self.letter}', end='{self.end}')"


if __name__ == "__main__":
    c = Coords('A:1')
    print(c)
