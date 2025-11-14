"""Utility functions for the billiard module."""

from sympy import Matrix, diff, solve, symbols

from billiard.ball import Ball
from billiard.contour import Contour


def find_intersection_parametric(
    ball: Ball,
    contour: Contour,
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

    s, t = symbols("s t")
    solutions = solve([ball.x - contour.x, ball.y - contour.y], (s, t), dict=True)
    print(solutions)
    # Return None if intersection is not found
    if len(solutions) == 0:
        return None
    # Return None if intersection is outside parametric bounds
    closest_soln = None
    for solution in solutions:
        # this feels a little squishy - any more robust way to handle?
        if (
            (solution[s] > 1e-8)
            & (solution[t] >= contour.bounds[0])
            & (solution[t] <= contour.bounds[1])
        ):
            if closest_soln is None:
                closest_soln = (solution[s], solution[t])
            elif (
                (ball.x.subs(s, closest_soln[s]) - ball.location[0]) ** 2
                + (ball.y.subs(s, closest_soln[s]) - ball.location[1]) ** 2
            ) < (
                (closest_soln[0] - ball.location[0]) ** 2
                + (closest_soln[1] - ball.location[1]) ** 2
            ):
                closest_soln = (solution[s], solution[t])
    if closest_soln is None:
        return None
    return closest_soln, Matrix(
        [
            ball.x.subs(s, closest_soln[0]),
            ball.y.subs(s, closest_soln[0]),
        ]
    ).evalf()


def find_normal(param_eq: Contour, t_value: float) -> Matrix:
    """Find the derivative of parametric equation at specified value."""
    t = symbols("t")
    xoutput = diff(param_eq.x, t)
    youtput = diff(param_eq.y, t)
    return (
        Matrix([-youtput.subs(t, t_value), xoutput.subs(t, t_value)])
        .normalized()
        .evalf()
    )


def reflection_vector(incident: Matrix, normal: Matrix) -> Matrix:
    """Find the reflection vector."""
    return (incident - 2 * normal.dot(incident) * normal).evalf()
