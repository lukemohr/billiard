"""Unit tests for Contour class and functions."""

from billiard import contour


def test_line() -> None:
    """Test basic lines are created correctly."""
    # Test basic flat line
    hor_line = contour.Line(start_point=(0, 0), end_point=(1, 0))
    assert hor_line.x(0) == 0
    assert hor_line.y(0) == 0
    assert hor_line.x(1) == 1
    assert hor_line.y(1) == 0
    assert hor_line.x(0.5) == 0.5  # noqa: PLR2004
    assert hor_line.y(0.5) == 0
    # Test basic vertical line
    ver_line = contour.Line(start_point=(0, 0), end_point=(0, 1))
    assert ver_line.x(0) == 0
    assert ver_line.y(0) == 0
    assert ver_line.x(1) == 0
    assert ver_line.y(1) == 1
    assert ver_line.x(0.5) == 0
    assert ver_line.y(0.5) == 0.5  # noqa: PLR2004
    # Test sloped line
    slope_line = contour.Line(start_point=(2, 1), end_point=(-1, 0))
    assert slope_line.x(0) == 2  # noqa: PLR2004
    assert slope_line.y(0) == 1
    assert slope_line.x(1) == -1
    assert slope_line.y(1) == 0
    assert slope_line.x(0.5) == 0.5  # noqa: PLR2004
    assert slope_line.y(0.5) == 0.5  # noqa: PLR2004
