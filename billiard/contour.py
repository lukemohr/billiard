"""Contours that define portions of a billiard table boundary."""

from sympy import symbols
from sympy.core.expr import Expr


# TODO: How do we enforce bounds such that we capture the full arclength around the
# table? What are the requirements on the domain?
class Contour:
    """Defines a portion of a billiard table boundary.

    A contour assumes a domain of t = [0,1].
    """

    x: Expr
    y: Expr
    bounds: list[float]


class Line(Contour):
    """Define a line contour."""

    def __init__(
        self,
        start_point: tuple[float, float],
        end_point: tuple[float, float],
    ) -> None:
        """Define a line parameterization based on two points."""
        self.bounds = [0, 1]
        t = symbols("t")
        self.x = start_point[0] + (end_point[0] - start_point[0]) * t
        self.y = start_point[1] + (end_point[1] - start_point[1]) * t
