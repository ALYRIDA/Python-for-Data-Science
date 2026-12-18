from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Constructor: build a Baratheon with the family traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self) -> str:
        """Return the family traits as a string."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self) -> str:
        """Return the same string as the representation."""
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Constructor: build a Lannister with the family traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self) -> str:
        """Return the family traits as a string."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self) -> str:
        """Return the same string as the representation."""
        return self.__str__()

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """Create a Lannister character and return it."""
        return cls(first_name, is_alive)
