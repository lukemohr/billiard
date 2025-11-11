"""Unit tests for Ball class and functions."""

import numpy as np

from billiard import ball


def test_ball_move() -> None:
    """Test basic ball movement."""
    test_ball = ball.Ball(
        speed=1,
        direction=np.array([1.0, 0.5]),
        location=np.array([0.0, 0.0]),
    )
    test_ball.move(2)
    assert np.allclose(test_ball.location, np.array([2, 1]))
