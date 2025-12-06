"""
Advent of Code 2025 - Day 1
Day 1: Secret Entrance
"""

from pathlib import Path
import math


class Solution:
  # Expected results for example input (from problem description)
  EXPECTED_PART1_EXAMPLE = 3
  EXPECTED_PART2_EXAMPLE = 6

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
    result = self.count_0_stops(lines)
    return result

  def part2(self):
    """Solve part 2 of the problem."""
    lines = self.data.splitlines()
    result = self.count_0_stops(lines, by_clicks=True)
    return result

  def count_0_stops(self, lines, starting_point = 50, by_clicks = False) -> int:
    current_position = starting_point
    count = 0
    for line in lines:
      current_position, click_zero_count = self.execute_instruction(line, current_position)
      if current_position == 0 and not by_clicks:
        count += 1
      elif by_clicks:
        count += click_zero_count
    return count if not by_clicks else count

  def execute_instruction(self, instruction: str, current_position: int) -> tuple[int, int]:
    direction, value = instruction[0], instruction[1:]
    value = int(value)
    total_clicked_0s = 0
    if direction == "L":
      current_position, clicked_0s = self.turn_left(value, current_position)
      total_clicked_0s += clicked_0s
    elif direction == "R":
      current_position, clicked_0s = self.turn_right(value, current_position)
      total_clicked_0s += clicked_0s
    return current_position, total_clicked_0s

  def turn_left(self, amount: int, current_position: int) -> tuple[int, int]:
    clicked_0s = 1 if current_position - amount <= 0 and not current_position == 0 else 0
    clicked_0s += math.floor(abs((current_position - amount) / 100))
    return (current_position - amount) % 100, clicked_0s

  def turn_right(self, amount: int, current_position: int) -> tuple[int, int]:
    clicked_0s = math.floor((current_position + amount) / 100)
    return (current_position + amount) % 100, clicked_0s


# Allow direct execution for quick testing
if __name__ == "__main__":
  sol = Solution()
  print("Part 1:", sol.part1())
  print("Part 2:", sol.part2())
