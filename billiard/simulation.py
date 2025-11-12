"""Logic for billiards."""

import billiard.utilities as util
from billiard.ball import Ball
from billiard.table import Table


class Simulation:
    """Create the logic for billiard simulation."""

    table: Table
    ball: Ball

    def __init__(self, table: Table, ball: Ball) -> None:
        """Initialize the simulation."""
        self.table = table
        self.ball = ball

    def next_collision_update(
        self,
    ) -> None:
        """Determine the next collision location."""
        next_intersection = None
        params = None
        contour_idx = None
        # Find next intersection by looking at intersections with each contour.
        # If it intersects with several contours, the closest intersection
        # should be the next one.
        for i in range(len(self.table.contours)):
            result = util.find_intersection_parametric(
                self.ball,
                self.table.contours[i],
            )
            print(f"result: {result}")
            if (
                (result is not None)
                and (result[1] != self.ball.location)
                and (
                    (next_intersection is None)
                    or (
                        (next_intersection is not None)
                        and (
                            (result[1] - self.ball.location).norm()
                            < (next_intersection - self.ball.location).norm()
                        )
                    )
                )
            ):
                next_intersection = result[1]
                params = result[0]
                contour_idx = i
        if next_intersection is None:
            msg = "Next collision was not found."
            raise ValueError(msg)
        # Once we know where and when the intersection occurs, determine the
        # bounce angle and update the ball's location, direction, and path
        normal = util.find_normal(
            self.table.contours[contour_idx],
            params[1],
        )
        print(self.ball.direction, normal)
        print(normal.evalf())
        refl = util.reflection_vector(self.ball.direction, normal)
        # update ball location
        self.ball.location = next_intersection
        self.ball.direction = refl
        self.ball.set_movement_eqns()
