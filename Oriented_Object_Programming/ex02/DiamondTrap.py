from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Joffrey, the false king."""
    def get_eyes(self) -> str:
        """Get the eyes color."""
        return self.__dict__["eyes"]

    def set_eyes(self, color: str):
        """Set the eyes color."""
        self.__dict__["eyes"] = color

    def get_hairs(self) -> str:
        """Get the hairs color."""
        return self.__dict__["hairs"]

    def set_hairs(self, color: str):
        """Set the hairs color."""
        self.__dict__["hairs"] = color

    eyes = property(get_eyes, set_eyes)
    hairs = property(get_hairs, set_hairs)
