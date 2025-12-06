"""
Advent of Code 2025 - Day 2
Day 2: Gift Shop
"""

from pathlib import Path


class Solution:
  # Expected results for example input (from problem description)
  EXPECTED_PART1_EXAMPLE = 1227775554
  EXPECTED_PART2_EXAMPLE = 4174379265

  def __init__(self, input_file: str = "input.txt"):
    """Initialize solution with input file."""
    self.input_file = Path(__file__).parent / input_file
    self.data = self.load_input()

  def load_input(self):
    """Load and parse the input file."""
    with open(self.input_file) as f:
      return f.read().strip()

  def part1(self):
    """Solve part 1 of the problem."""
    self.data = self.data.replace("\n", "")
    lines = self.data.split(",")
    invalid_ids = set()
    for line in lines:
      low, high = line.split("-")
      invalid_ids.update(self.get_invalid_ids(low, high))
    return sum(invalid_ids)

  def part2(self):
    """Solve part 2 of the problem."""
    self.data = self.data.replace("\n", "")
    lines = self.data.split(",")
    invalid_ids = set()
    for line in lines:
      low, high = line.split("-")
      invalid_ids.update(self.get_invalid_ids_pt2(low, high))
    return sum(invalid_ids)

  def get_invalid_ids(self, low: str, high: str) -> set[int]:
    invalid_ids = set()
    ranges = []
    if len(low) == len(high):
      ranges.append((low, high))
    else:
      for length in range(len(low), len(high) + 1):
        start = low if length == len(low) else "1" + "0" * (length - 1)
        end = high if length == len(high) else "9" * length
        ranges.append((start, end))
    for start, end in ranges:
      if len(start) % 2 != 0 or len(end) % 2 != 0:
        continue
      half_length = len(start) // 2
      low_half = int(start[:half_length])
      high_half = int(end[:half_length])
      for half in range(low_half, high_half + 1):
        invalid = int(str(half) * 2)
        if invalid >= int(start) and invalid <= int(end):
          invalid_ids.add(invalid)
    return invalid_ids

  def get_invalid_ids_pt2(self, low: str, high: str) -> set[int]:
    invalid_ids = set()
    ranges = []
    if len(low) == len(high):
      ranges.append((low, high))
    else:
      for length in range(len(low), len(high) + 1):
        start = low if length == len(low) else "1" + "0" * (length - 1)
        end = high if length == len(high) else "9" * length
        ranges.append((start, end))
    for start, end in ranges:
      for length_pattern_check in range(1, len(start) // 2 + 1):
        if len(start) % length_pattern_check != 0:
          continue
        low_start = int(start[:length_pattern_check])
        high_start = int(end[:length_pattern_check])
        for start_pattern in range(low_start, high_start + 1):
          pattern_str = str(start_pattern)
          repeated_pattern = pattern_str * (len(start) // length_pattern_check)
          invalid = int(repeated_pattern)
          if invalid >= int(start) and invalid <= int(end):
            invalid_ids.add(invalid)
    return invalid_ids

# Allow direct execution for quick testing
if __name__ == "__main__":
  sol = Solution()
  print("Part 1:", sol.part1())
  print("Part 2:", sol.part2())
