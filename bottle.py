from uuid import uuid4 as uuid

class Bottle:
    """
    This is an individual Bottle.
    Bottle references a single bottle for the bottleship [instead of 'battleship'] game.
    """
    def __init__(self, name: str) -> None:
        self.id = uuid()
        self.is_destroyed = False
        self.name = name
    
    def __repr__(self) -> str:
        return f"Bottle(id='{self.id}', name='{self.name}')"
    
    def destroy(self):
        self.is_destroyed = True

if __name__ == "__main__":
    b = Bottle("Destroyer")
    print(b)
