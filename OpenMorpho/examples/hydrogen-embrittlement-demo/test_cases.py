"""
test_cases.py

Defines the four test cases (Case A, B, C, D) for the hydrogen embrittlement demo.

These correspond to the scenarios described in Section 5.2 of the paper.
"""

from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class TestCase:
    """A single test case for the demo."""
    id: str
    name: str
    description: str
    context: Dict[str, Any]
    expected_conclusion: str
    expected_certain: bool
    note: str = ""


def get_test_cases() -> List[TestCase]:
    """Return a list of all four test cases."""
    return [
        # --- Case A: All conditions met (Positive) ---
        TestCase(
            id="Case_A",
            name="Positive: All conditions met",
            description="High-strength steel component in hydrogen environment under tensile load.",
            context={
                "root_hydrogen_env": True,
                "root_susceptible_alloy": True,
                "root_tensile_stress": True
            },
            expected_conclusion="Yes",
            expected_certain=True,
            note="All three necessary conditions are satisfied."
        ),
        # --- Case B: Missing stress (Negative) ---
        TestCase(
            id="Case_B",
            name="Negative: No tensile stress",
            description="High-strength steel component in hydrogen environment, but is stress-free (annealed).",
            context={
                "root_hydrogen_env": True,
                "root_susceptible_alloy": True,
                "root_tensile_stress": False
            },
            expected_conclusion="No",
            expected_certain=True,
            note="Missing tensile stress triggers a hard constraint block."
        ),
        # --- Case C: Non-susceptible material (Negative) ---
        TestCase(
            id="Case_C",
            name="Negative: Non-susceptible material",
            description="Austenitic stainless steel component in hydrogen environment under tensile load.",
            context={
                "root_hydrogen_env": True,
                "root_susceptible_alloy": False,
                "root_tensile_stress": True
            },
            expected_conclusion="No",
            expected_certain=True,
            note="Non-susceptible material triggers a hard constraint block."
        ),
        # --- Case D: Unknown conditions (Boundary) ---
        TestCase(
            id="Case_D",
            name="Boundary: Unknown stress and material",
            description="An alloy component in hydrogen environment, but susceptibility and stress state are unknown.",
            context={
                "root_hydrogen_env": True,
                "root_susceptible_alloy": None,
                "root_tensile_stress": None
            },
            expected_conclusion="Cannot Determine",
            expected_certain=False,
            note="Missing critical information triggers MSE-based validation request."
        )
    ]


def format_result(test: TestCase, actual: str, certain: bool, subgraph_str: str) -> str:
    """Format a single test result for display."""
    lines = []
    lines.append("=" * 70)
    lines.append(f"Test Case: {test.id} - {test.name}")
    lines.append(f"Description: {test.description}")
    lines.append("-" * 70)
    lines.append(f"Context: {test.context}")
    lines.append(f"Expected: {test.expected_conclusion} (certain={test.expected_certain})")
    lines.append(f"Actual: {actual} (certain={certain})")
    lines.append(f"Match: {'✅ Pass' if actual == test.expected_conclusion else '❌ Fail'}")
    lines.append(f"Note: {test.note}")
    lines.append("-" * 70)
    lines.append(subgraph_str)
    lines.append("=" * 70)
    return "\n".join(lines)