"""Ball class to encapsulate properties for the bouncing object."""

from sympy import Matrix, symbols
from sympy.core.expr import Expr


class Ball:
    """Defines properties of bouncing object in billiard."""

    speed: float
    direction: Matrix
    location: Matrix
    x: Expr
    y: Expr

    def __init__(
        self,
        speed: float,
        direction: list[float],
        location: list[float],
    ) -> None:
        """Initialize the Ball class."""
        self.speed = speed
        self.direction = Matrix(direction)
        self.location = Matrix(location)
        self.set_movement_eqns()

    def set_movement_eqns(self) -> None:
        """Set parametric movement equations."""
        s = symbols("s")
        self.x = self.location[0] + self.speed * self.direction[0] * s
        self.y = self.location[1] + self.speed * self.direction[1] * s
