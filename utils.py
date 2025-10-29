class Coords:
    def __init__(self, start: str, end: int) -> None:
        self.letter = start
        self.end = end
    
    def __repr__(self) -> str:
        return f"Coords(start='{self.letter}', end='{self.end}')"
    
    
if __name__ == "__main__":
    c = Coords('A', 0)
    print(c)