"""Ball class to encapsulate properties for the bouncing object."""

from collections.abc import Callable

import numpy as np


class Ball:
    """Defines properties of bouncing object in billiard."""

    speed: float
    direction: np.ndarray
    location: np.ndarray
    x: Callable[[float], float]
    y: Callable[[float], float]

    def __init__(
        self,
        speed: float = 0.0,
        direction: np.ndarray | None = None,
        location: np.ndarray | None = None,
    ) -> None:
        """Initialize the Ball class."""
        self.speed = speed
        self.direction = np.array([1.0, 0.0]) if direction is None else direction
        self.location = np.array([0.0, 0.0]) if location is None else location
        self.set_movement_eqns()

    def move(self, delta_t: float) -> None:
        """Update the location of the Ball.

        Assumes no collisions occur in this time frame.

        Parameters
        ----------
        delta_t:
            Amount of time elapsed during move.

        Updates
        -------
        self.location: Updates based on direction, speed, and time elapsed.

        """
        self.location += self.speed * self.direction * delta_t

    def set_movement_eqns(self) -> None:
        """Set parametric movement equations."""
        self.x = lambda t: self.location[0] + self.speed * self.direction[0] * t
        self.y = lambda t: self.location[1] + self.speed * self.direction[1] * t
