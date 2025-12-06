"""
Advent of Code 2025 - Day 6
Day 6: Trash Compactor
"""

from pathlib import Path


class Solution:
  # Expected results for example input (from problem description)
  EXPECTED_PART1_EXAMPLE = 4277556
  EXPECTED_PART2_EXAMPLE = 3263827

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
    operations = []
    values = []
    results = []
    for line in lines:
      parts = line.split()
      if not parts[0].isdigit():
        operations = parts
        break
      values.append(list(map(int, parts)))
    for idx, op in enumerate(operations):
      if op == "+":
        result = 0
        for row in values:
          result += row[idx]
        results.append(result)
      elif op == "*":
        result = 1
        for row in values:
          result *= row[idx]
        results.append(result)
    return sum(results)

  def part2(self):
    lines = self.data.splitlines()
    value_lines = lines[:-1]
    operations = lines[-1]
    results = []
    max_line_length = max(len(value_line) for value_line in value_lines)
    column_values = []
    for idx in range(max_line_length - 1, -1, -1):
      if all(value_line[idx] == ' ' for value_line in value_lines if idx < len(value_line)):
        continue
      column_chars = []
      for value_line in value_lines:
        if idx < len(value_line):
          column_chars.append(value_line[idx])
        else:
          column_chars.append('')
      column_str = ''.join(column_chars).strip()
      column_value = int(column_str) if column_str.isdigit() else 0
      column_values.append(column_value)
      op = operations[idx] if idx < len(operations) else ''
      if op == "+":
        results.append(sum(column_values))
        column_values = []
      elif op == "*":
        prod = 1
        for val in column_values:
          prod *= val
        results.append(prod)
        column_values = []
    return sum(results)


# Allow direct execution for quick testing
if __name__ == "__main__":
  sol = Solution()
  print("Part 1:", sol.part1())
  print("Part 2:", sol.part2())
