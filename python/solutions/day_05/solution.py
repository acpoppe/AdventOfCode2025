"""
Advent of Code 2025 - Day 5
Day 5: Cafeteria
"""

from pathlib import Path


class Solution:
  # Expected results for example input (from problem description)
  EXPECTED_PART1_EXAMPLE = 3
  EXPECTED_PART2_EXAMPLE = 14

  def __init__(self, input_file: str = "input.txt"):
    """Initialize solution with input file."""
    self.input_file = Path(__file__).parent / input_file
    self.data = self.load_input()

  def load_input(self):
    """Load and parse the input file."""
    with open(self.input_file) as f:
      return f.read().strip()

  def part1(self):
    range_list, fresh_list = self.data.split("\n\n")
    fresh_ranges = [tuple(map(int, line.split('-'))) for line in range_list.splitlines()]
    fresh_ingredients = [int(line) for line in fresh_list.splitlines()]
    fresh_ids = set()
    for fresh_id in fresh_ingredients:
      for r in fresh_ranges:
        if r[0] <= fresh_id <= r[1]:
          fresh_ids.update({fresh_id})
          break
    return len(fresh_ids)

  def part2(self):
    range_list, _ = self.data.split("\n\n")
    fresh_ranges = [tuple(map(int, line.split('-'))) for line in range_list.splitlines()]
    condensed_ranges = self.condense_ranges(fresh_ranges)
    total_count = 0
    for start, end in condensed_ranges:
      total_count += end - start + 1
    return total_count

  def condense_ranges(self, ranges: list[tuple[int, ...]]) -> list[tuple[int, int]]:
    sorted_ranges = sorted(ranges, key=lambda x: x[0])
    condensed = []
    current_start, current_end = sorted_ranges[0]
    for start, end in sorted_ranges[1:]:
      if start <= current_end + 1:
        current_end = max(current_end, end)
      else:
        condensed.append((current_start, current_end))
        current_start, current_end = start, end
    condensed.append((current_start, current_end))
    return condensed




# Allow direct execution for quick testing
if __name__ == "__main__":
  sol = Solution()
  print("Part 1:", sol.part1())
  print("Part 2:", sol.part2())
