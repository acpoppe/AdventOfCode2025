"""
Advent of Code 2025 - Day 3
Day 3: Lobby
"""

from pathlib import Path


class Solution:
  # Expected results for example input (from problem description)
  EXPECTED_PART1_EXAMPLE = 357
  EXPECTED_PART2_EXAMPLE = 3121910778619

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
    lines = self.data.splitlines()
    max_joltages = []
    for battery_bank in lines:
      highest_joltage = self.get_highest_joltage(battery_bank, 2)
      max_joltages.append(highest_joltage)
    return sum(max_joltages)

  def part2(self):
    """Solve part 2 of the problem."""
    lines = self.data.splitlines()
    max_joltages = []
    for battery_bank in lines:
      highest_joltage = self.get_highest_joltage(battery_bank, 12)
      max_joltages.append(highest_joltage)
    return sum(max_joltages)

  def get_highest_joltage(self, battery_bank: str, digits: int) -> int:
    elements_to_lose = -len(battery_bank) - 1
    max_joltage = 0
    for check_digit in range(digits, 0, -1):
      current_max = 0
      iter_elements_to_lose = 0
      for idx, char in enumerate(battery_bank[len(battery_bank) - check_digit:elements_to_lose - 1:-1]):
        current_max = max(current_max, int(char))
        if current_max == int(char):
          if elements_to_lose < 0:
            iter_elements_to_lose = len(battery_bank) + 1 - check_digit - idx
          else:
            iter_elements_to_lose = len(battery_bank) - check_digit - elements_to_lose + 1 - idx
      if elements_to_lose < 0:
        elements_to_lose = iter_elements_to_lose
      else:
        elements_to_lose += iter_elements_to_lose
      max_joltage = current_max * (10 ** (check_digit - 1)) + max_joltage
    return max_joltage

# Allow direct execution for quick testing
if __name__ == "__main__":
  sol = Solution()
  print("Part 1:", sol.part1())
  print("Part 2:", sol.part2())
