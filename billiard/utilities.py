"""Utility functions for the billiard module."""

import numpy as np
from scipy.differentiate import derivative
from scipy.optimize import fsolve

from billiard.ball import Ball
from billiard.contour import Contour


def find_intersection_parametric(
    param_eq1: Ball | Contour,
    param_eq2: Ball | Contour,
    initial_guess: tuple = (0, 0),
) -> tuple | None:
    """Find the intersection point of two parametric functions.

    Parameters
    ----------
    param_eq1:
        Object that holds parameterized equations for x,y
    param_eq2:
        Object that holds parameterized equations for x,y
    initial_guess:
        Initial guess for intersection solution

    Returns
    -------
    tuple | None
        A tuple containing the parameter values (t, s) at the intersection,
        and the (x, y) coordinates of the intersection point. Returns None if
        no intersection is found.

    """

    def equations(params: tuple) -> tuple:
        t, s = params
        x1, y1 = param_eq1.x(t), param_eq1.y(t)
        x2, y2 = param_eq2.x(s), param_eq2.y(s)
        return (x1 - x2, y1 - y2)

    output = fsolve(equations, initial_guess, full_output=True)
    # Return None if intersection is not found
    if output[2] == 1:
        t, s = output[0]
    else:
        return None
    # Return None if intersection is outside parametric bounds
    outside_eq1_bounds = isinstance(param_eq1, Contour) and (t < 0 or t > 1)
    outside_eq2_bounds = isinstance(param_eq2, Contour) and (s < 0 or s > 1)
    wrong_ball1_direc = isinstance(param_eq1, Ball) and (t < 0)
    wrong_ball2_direc = isinstance(param_eq2, Ball) and (s < 0)
    if (
        outside_eq1_bounds
        or outside_eq2_bounds
        or wrong_ball1_direc
        or wrong_ball2_direc
    ):
        return None
    x, y = param_eq1.x(t), param_eq1.y(t)
    return np.array([t, s]), np.array([x, y])


def find_normal(param_eq: Ball | Contour, t_value: float) -> np.ndarray:
    """Find the derivative of parametric equation at specified value."""
    xoutput = derivative(param_eq.x, t_value)
    youtput = derivative(param_eq.y, t_value)
    if (not xoutput.success) or (not youtput.success):
        msg = "Tangent of contour could not be found."
        raise ValueError(msg)
    normal = np.array([-youtput.df, xoutput.df])
    return normal / np.linalg.norm(normal)


def reflection_vector(incident: np.ndarray, normal: np.ndarray) -> np.ndarray:
    """Find the reflection vector."""
    return incident - 2 * np.dot(normal, incident) * normal
