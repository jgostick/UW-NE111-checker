"""Regression coverage for the public Assignment 10 cases."""

from __future__ import annotations

from textwrap import dedent

import pytest

from ne111_checker.isolated import run_question_isolated
from ne111_checker.registry import get_assignment

# These stubs reproduce only the public handout examples.
PUBLIC_ANSWERS = {
    "Q1": "import numpy as np\ndef A10Q1(x, y):\n    return np.array([1.0, 2.0, 5.0, 6.0])\n",
    "Q2": "import numpy as np\ndef A10Q2(y, k):\n    return np.array([4.0, 6.0, 8.0])\n",
    "Q3": "def A10Q3(f, df, x0, tol=1e-6, max_iter=100):\n    return 3.0, 4\n",
    "Q4": "def A10Q4(table, target):\n    return 2 if target > 40 else 0\n",
    "Q5": "def A10Q5(h0, k, t_end, dt):\n    return 0.998\n",
    "Q6": "def A10Q6(f, a, b, tol=1e-5, max_doublings=12):\n    return 2.0, 256\n",
}


def test_a10_specification() -> None:
    assignment = get_assignment("A10")
    assert assignment.expected_filename == "A10.py"
    assert not assignment.notebook_submission
    assert [question.id for question in assignment.questions] == [
        f"Q{number}" for number in range(1, 7)
    ]


@pytest.mark.parametrize("question", PUBLIC_ANSWERS)
def test_a10_accepts_public_examples(tmp_path, question: str) -> None:
    submission = tmp_path / "A10.py"
    submission.write_text(PUBLIC_ANSWERS[question], encoding="utf-8")

    result = run_question_isolated("A10", question, submission, timeout=10)

    assert result.passed, result.to_dict()


@pytest.mark.parametrize(
    ("question", "source"),
    (
        ("Q3", "def A10Q3(f, df, x0, tol=1e-6, max_iter=100):\n    return 3.0, 5\n"),
        ("Q4", "def A10Q4(table, target):\n    return 3\n"),
        ("Q5", "def A10Q5(h0, k, t_end, dt):\n    return 1.0\n"),
        (
            "Q6",
            "def A10Q6(f, a, b, tol=1e-5, max_doublings=12):\n    return 2.0, 128\n",
        ),
    ),
)
def test_a10_rejects_wrong_answers(tmp_path, question: str, source: str) -> None:
    submission = tmp_path / "A10.py"
    submission.write_text(dedent(source), encoding="utf-8")

    result = run_question_isolated("A10", question, submission, timeout=10)

    assert not result.passed
    assert not any(
        "worker" in check.message.lower()
        for case in result.cases
        for check in case.checks
    )
