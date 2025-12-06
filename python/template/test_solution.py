"""Tests for Day {N} solution."""
import pytest
import sys
from pathlib import Path

# Add parent directory to path to import solution
sys.path.insert(0, str(Path(__file__).parent.parent))

from solutions.day_{N:02d}.solution import Solution


def test_part1_example():
    """Test part 1 with example input."""
    sol = Solution("example.txt")
    result = sol.part1()
    expected = Solution.EXPECTED_PART1_EXAMPLE
    assert result == expected, f"Expected {expected}, got {result}"


def test_part2_example():
    """Test part 2 with example input."""
    sol = Solution("example.txt")
    result = sol.part2()
    expected = Solution.EXPECTED_PART2_EXAMPLE
    assert result == expected, f"Expected {expected}, got {result}"


# Optional: Add real input tests after solving
@pytest.mark.skip(reason="Only run after solving with real input")
def test_part1_real():
    """Test part 1 with real input (for regression testing)."""
    sol = Solution("input.txt")
    result = sol.part1()
    # TODO: Set actual answer after first successful submission
    expected = None
    assert result == expected


@pytest.mark.skip(reason="Only run after solving with real input")
def test_part2_real():
    """Test part 2 with real input (for regression testing)."""
    sol = Solution("input.txt")
    result = sol.part2()
    # TODO: Set actual answer after first successful submission
    expected = None
    assert result == expected
