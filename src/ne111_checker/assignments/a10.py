"""Public checks for Assignment 10."""

from __future__ import annotations

import numpy as np

from ..checks import Approx, Equals, TypeIs
from ..models import Assignment, Case, Question

ASSIGNMENT = Assignment(
    id="A10",
    title="Assignment 10",
    questions=(
        Question(
            "Q1",
            "Numerical derivative from sampled data",
            (
                Case(
                    "Q1.1",
                    args=(
                        np.array([0.0, 1.0, 2.0, 4.0]),
                        np.array([0.0, 1.0, 4.0, 16.0]),
                    ),
                    checks=(Approx(np.array([1.0, 2.0, 5.0, 6.0])), TypeIs(np.ndarray)),
                ),
            ),
        ),
        Question(
            "Q2",
            "Fast moving-window average",
            (
                Case(
                    "Q2.1",
                    args=(np.array([2.0, 4.0, 6.0, 8.0, 10.0]), 3),
                    checks=(Approx(np.array([4.0, 6.0, 8.0])), TypeIs(np.ndarray)),
                ),
            ),
        ),
        Question(
            "Q3",
            "Root finding with bisection",
            (
                Case(
                    "Q3.1",
                    args=(lambda x: x**2 - 9.0, 0.0, 5.0),
                    checks=(Approx(3.0, atol=1e-6),),
                ),
            ),
        ),
        Question(
            "Q4",
            "Count threshold crossings",
            (
                Case(
                    "Q4.1",
                    args=([1.0, 3.0, 4.0, 2.0, 0.0, 3.0], 2.5),
                    checks=(Equals(3),),
                ),
                Case(
                    "Q4.2",
                    args=([1.0, 3.0, 4.0, 2.0, 0.0, 3.0], 5.0),
                    checks=(Equals(0),),
                ),
            ),
        ),
        Question(
            "Q5",
            "Draining tank with Euler's method",
            (
                Case(
                    "Q5.1",
                    args=(4.0, 0.5, 4.0, 0.01),
                    checks=(Approx(0.998, rtol=1e-3),),
                ),
            ),
        ),
        Question(
            "Q6",
            "Trapezoid rule integration",
            (
                Case(
                    "Q6.1",
                    args=(np.sin, 0.0, np.pi, 4),
                    checks=(Approx(1.89612, rtol=1e-5),),
                ),
                Case(
                    "Q6.2",
                    args=(np.sin, 0.0, np.pi, 400),
                    checks=(Approx(2.0, rtol=1e-4),),
                ),
            ),
        ),
    ),
)
