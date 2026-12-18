from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class for all characters."""

    @abstractmethod
    def __init__(self, first_name: str, is_alive: bool = True):
        """Constructor set the first name and the health state."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Change the health state of the character to False."""
        self.is_alive = False


class Stark(Character):
    """The Stark family, a noble house of Westeros."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Constructor build a Stark using the Character constructor."""
        super().__init__(first_name, is_alive)
