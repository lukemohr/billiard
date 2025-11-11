"""Table class to encapsulate properties for the billiard boundary."""

from billiard.contour import Contour, Line


class Table:
    """Holds information about the boundary of the billiard table."""

    contours: list[Contour]


class Rectangle(Table):
    """Representation of a rectangular table."""

    def __init__(
        self,
        first_corner: tuple[float, float],
        third_corner: tuple[float, float],
    ) -> None:
        """Create the contours for a rectangular table."""
        second_corner = (third_corner[0], first_corner[1])
        fourth_corner = (first_corner[0], third_corner[1])
        self.contours = [
            Line(start_point=first_corner, end_point=second_corner),
            Line(start_point=second_corner, end_point=third_corner),
            Line(start_point=third_corner, end_point=fourth_corner),
            Line(start_point=fourth_corner, end_point=first_corner),
        ]
