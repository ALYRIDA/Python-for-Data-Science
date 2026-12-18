class calculator:
    """Calculations between a vector and a scalar."""

    def __init__(self, vector: list) -> None:
        """Store the vector."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add a scalar to every element, then print the vector."""
        self.vector = [x + object for x in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply every element by a scalar, then print the vector."""
        self.vector = [x * object for x in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract a scalar from every element, then print the vector."""
        self.vector = [x - object for x in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide every element by a scalar, then print the vector."""
        try:
            if object == 0:
                raise ZeroDivisionError
            self.vector = [x / object for x in self.vector]
        except ZeroDivisionError:
            print("Error: division by zero")
            return
        print(self.vector)
