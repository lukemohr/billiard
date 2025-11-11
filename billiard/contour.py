"""Contours that define portions of a billiard table boundary."""

from collections.abc import Callable


class Contour:
    """Defines a portion of a billiard table boundary.

    A contour assumes a domain of t = [0,1].
    """

    x: Callable[[float], float]
    y: Callable[[float], float]


class Line(Contour):
    """Define a line contour."""

    def __init__(
        self,
        start_point: tuple[float, float],
        end_point: tuple[float, float],
    ) -> None:
        """Define a line parameterization based on two points."""
        self.x = lambda t: start_point[0] + (end_point[0] - start_point[0]) * t
        self.y = lambda t: start_point[1] + (end_point[1] - start_point[1]) * t
