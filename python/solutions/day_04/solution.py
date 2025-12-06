"""
Advent of Code 2025 - Day 4
Day 4: Printing Department
"""

from pathlib import Path
from lib.utils import create_grid


class Solution:
  # Expected results for example input (from problem description)
  EXPECTED_PART1_EXAMPLE = 13
  EXPECTED_PART2_EXAMPLE = 43

  def __init__(self, input_file: str = "input.txt"):
    """Initialize solution with input file."""
    self.input_file = Path(__file__).parent / input_file
    self.data = self.load_input()

  def load_input(self):
    """Load and parse the input file."""
    with open(self.input_file) as f:
      return f.read().strip()

  def part1(self):
    lines = self.data.splitlines()
    grid = create_grid(lines)
    return self.get_accessible_paper_roll_count(grid)

  def part2(self):
    lines = self.data.splitlines()
    grid = create_grid(lines)
    return self.remove_accessible_paper_rolls(grid, 0)

  def get_accessible_paper_roll_count(self, grid: list[list[str]]) -> int:
    count = 0
    for y, row in enumerate(grid):
      for x, cell in enumerate(row):
        if cell == '@' and self.is_paper_roll_accessible(grid, x, y):
          count += 1
    return count

  def remove_accessible_paper_rolls(self, grid: list[list[str]], rows_removed: int) -> int:
    if self.get_accessible_paper_roll_count(grid) == 0:
      return rows_removed
    accessible_coordinates = self.get_accessible_roll_coordinates(grid)
    for x, y in accessible_coordinates:
      grid[y][x] = '.'
    return self.remove_accessible_paper_rolls(grid, rows_removed + len(accessible_coordinates))

  def get_accessible_roll_coordinates(self, grid: list[list[str]]) -> list[tuple[int, int]]:
    accessible_coords = []
    for y, row in enumerate(grid):
      for x, cell in enumerate(row):
        if cell == '@' and self.is_paper_roll_accessible(grid, x, y):
          accessible_coords.append((x, y))
    return accessible_coords

  def is_paper_roll_accessible(self, grid: list[list[str]], x: int, y: int) -> bool:
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)]
    adjacent_rolls = 0
    for dx, dy in directions:
      nx, ny = x + dx, y + dy
      if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]):
        if grid[ny][nx] == '@':
          adjacent_rolls += 1
    return adjacent_rolls < 4

# Allow direct execution for quick testing
if __name__ == "__main__":
  sol = Solution()
  print("Part 1:", sol.part1())
  print("Part 2:", sol.part2())
