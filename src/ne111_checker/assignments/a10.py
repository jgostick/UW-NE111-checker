"""Public checks for Assignment 10."""

from __future__ import annotations

import numpy as np

from ..checks import Approx, Equals, ItemAt, LengthIs, TypeIs
from ..models import Assignment, Case, Question

_TABLE = [10.0, 20.0, 35.0, 50.0, 80.0]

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
            "Root finding with Newton's method",
            (
                Case(
                    "Q3.1",
                    args=(lambda x: x**2 - 9.0, lambda x: 2.0 * x, 5.0),
                    kwargs={"tol": 1e-8},
                    checks=(
                        TypeIs(tuple),
                        LengthIs(2),
                        ItemAt(0, Approx(3.0, atol=1e-7)),
                        ItemAt(1, Equals(4)),
                    ),
                ),
            ),
        ),
        Question(
            "Q4",
            "Binary search on a calibration table",
            (
                Case("Q4.1", args=(_TABLE, 42.0), checks=(Equals(2),)),
                Case("Q4.2", args=(_TABLE, 12.0), checks=(Equals(0),)),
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
            "Automatic step-doubling integration",
            (
                Case(
                    "Q6.1",
                    args=(np.sin, 0.0, np.pi),
                    kwargs={"tol": 1e-4},
                    checks=(
                        TypeIs(tuple),
                        LengthIs(2),
                        ItemAt(0, Approx(2.0, rtol=1e-3)),
                        ItemAt(1, Equals(256)),
                    ),
                ),
            ),
        ),
    ),
)
