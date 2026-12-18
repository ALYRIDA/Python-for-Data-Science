import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generate a random 15-character lowercase ID."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A student with a login and a random id."""

    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False, default_factory=generate_id)

    def __post_init__(self) -> None:
        """Initialize the student login from name and surname."""
        self.login = self.name[:1].upper() + self.surname


def main() -> None:
    """Run module entry point."""
    return None


if __name__ == "__main__":
    main()
