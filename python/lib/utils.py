"""Common utility functions for Advent of Code solutions."""
import re
from typing import List, Tuple


def extract_numbers(text: str, include_negative: bool = True) -> List[int]:
    """
    Extract all numbers from a string.

    Args:
        text: String to extract numbers from
        include_negative: If True, include negative numbers

    Returns:
        List of integers found in the string

    Examples:
        >>> extract_numbers("abc 123 def 456")
        [123, 456]
        >>> extract_numbers("x=-5, y=10")
        [-5, 10]
    """
    if include_negative:
        pattern = r'-?\d+'
    else:
        pattern = r'\d+'

    return [int(x) for x in re.findall(pattern, text)]


def create_grid(lines: List[str]) -> List[List[str]]:
    """
    Convert list of strings to a 2D grid of characters.

    Args:
        lines: List of strings (each string is a row)

    Returns:
        2D list where grid[y][x] is the character at row y, column x

    Example:
        >>> create_grid(["abc", "def"])
        [['a', 'b', 'c'], ['d', 'e', 'f']]
    """
    return [list(line) for line in lines]


def get_neighbors(x: int, y: int, diagonal: bool = False, grid_width: int = None, grid_height: int = None) -> List[Tuple[int, int]]:
    """
    Get neighboring coordinates for a given position.

    Args:
        x: X coordinate
        y: Y coordinate
        diagonal: If True, include diagonal neighbors
        grid_width: If provided, filter out neighbors outside grid bounds
        grid_height: If provided, filter out neighbors outside grid bounds

    Returns:
        List of (x, y) tuples for valid neighbors

    Example:
        >>> get_neighbors(1, 1)
        [(0, 1), (2, 1), (1, 0), (1, 2)]
        >>> get_neighbors(1, 1, diagonal=True)
        [(0, 1), (2, 1), (1, 0), (1, 2), (0, 0), (2, 0), (0, 2), (2, 2)]
    """
    neighbors = [
        (x - 1, y),  # Left
        (x + 1, y),  # Right
        (x, y - 1),  # Up
        (x, y + 1),  # Down
    ]

    if diagonal:
        neighbors.extend([
            (x - 1, y - 1),  # Up-left
            (x + 1, y - 1),  # Up-right
            (x - 1, y + 1),  # Down-left
            (x + 1, y + 1),  # Down-right
        ])

    # Filter by grid bounds if provided
    if grid_width is not None or grid_height is not None:
        neighbors = [
            (nx, ny) for nx, ny in neighbors
            if (grid_width is None or 0 <= nx < grid_width) and
               (grid_height is None or 0 <= ny < grid_height)
        ]

    return neighbors


def manhattan_distance(x1: int, y1: int, x2: int, y2: int) -> int:
    """
    Calculate Manhattan distance between two points.

    Args:
        x1, y1: First point coordinates
        x2, y2: Second point coordinates

    Returns:
        Manhattan distance

    Example:
        >>> manhattan_distance(0, 0, 3, 4)
        7
    """
    return abs(x2 - x1) + abs(y2 - y1)


def print_grid(grid: List[List[str]], highlight: List[Tuple[int, int]] = None):
    """
    Print a 2D grid with optional highlighted positions.

    Args:
        grid: 2D list of characters
        highlight: Optional list of (x, y) positions to highlight with *

    Example:
        >>> grid = [['a', 'b'], ['c', 'd']]
        >>> print_grid(grid)
        ab
        cd
    """
    highlight_set = set(highlight) if highlight else set()

    for y, row in enumerate(grid):
        line = ""
        for x, char in enumerate(row):
            if (x, y) in highlight_set:
                line += f"*{char}*"
            else:
                line += char
        print(line)


def transpose(grid: List[List[any]]) -> List[List[any]]:
    """
    Transpose a 2D grid (swap rows and columns).

    Args:
        grid: 2D list

    Returns:
        Transposed grid

    Example:
        >>> transpose([[1, 2, 3], [4, 5, 6]])
        [[1, 4], [2, 5], [3, 6]]
    """
    return list(map(list, zip(*grid)))


def rotate_90_clockwise(grid: List[List[any]]) -> List[List[any]]:
    """
    Rotate a 2D grid 90 degrees clockwise.

    Args:
        grid: 2D list

    Returns:
        Rotated grid

    Example:
        >>> rotate_90_clockwise([[1, 2], [3, 4]])
        [[3, 1], [4, 2]]
    """
    return [list(row) for row in zip(*grid[::-1])]


def chunks(lst: List[any], n: int) -> List[List[any]]:
    """
    Split a list into chunks of size n.

    Args:
        lst: List to split
        n: Chunk size

    Returns:
        List of chunks

    Example:
        >>> chunks([1, 2, 3, 4, 5], 2)
        [[1, 2], [3, 4], [5]]
    """
    return [lst[i:i + n] for i in range(0, len(lst), n)]
