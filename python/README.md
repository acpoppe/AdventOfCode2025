# Advent of Code 2025 - Python Framework

A modern, clean Python framework for solving Advent of Code 2025 problems with automated problem collection, answer submission, testing, and performance timing.

## Features

- **Automated Problem Collection**: Fetch problem descriptions, example inputs, and real inputs automatically
- **Built-in Timing**: Performance metrics displayed for every solution run
- **Auto-Submission**: Submit answers directly from the CLI with confirmation
- **Testing Framework**: pytest-based testing with separate example and real input tests
- **Simple Workflow**: Single `aoc` command with intuitive subcommands
- **Clean Templates**: Modern Python templates with best practices

## Setup

### 1. Install Dependencies

Make sure you have Python 3.10 or higher installed, then install dependencies:

```bash
cd AdventOfCode2025/python
python3 -m pip install -r requirements.txt
```

Or use a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Get Your Session Token

To fetch problems and submit answers, you need your Advent of Code session token:

1. Go to [adventofcode.com](https://adventofcode.com) and log in
2. Open browser developer tools (F12)
3. Go to **Application** → **Cookies** (Chrome) or **Storage** → **Cookies** (Firefox)
4. Find the `session` cookie and copy its **value** (a long hexadecimal string)
5. The first time you run `./aoc init`, you'll be prompted to enter this token
6. It will be saved to `.session` file (gitignored) for future use

## Usage

### Initialize a Day

Fetch the problem description, example input, and real input:

```bash
./aoc init 1
```

This creates:
```
solutions/day_01/
├── solution.py    # Your solution code
├── example.txt    # Example input from problem
└── input.txt      # Real puzzle input

tests/test_day_01.py  # Test file
```

### Implement Your Solution

Edit `solutions/day_01/solution.py`:

```python
class Solution:
    def part1(self):
        lines = self.data.splitlines()
        # Your solution here
        return result

    def part2(self):
        lines = self.data.splitlines()
        # Your solution here
        return result
```

### Run with Example Input

Test your solution with the example input first:

```bash
./aoc run 1 --test
```

Output:
```
============================================================
Day 1 - TEST mode
============================================================

Part 1: 142
  ⏱️  Execution time: 0.23ms

Part 2: 281
  ⏱️  Execution time: 0.45ms
```

### Run Specific Part

```bash
./aoc run 1 1 --test   # Run part 1 with example
./aoc run 1 2          # Run part 2 with real input
```

### Run Tests

Update expected values in `tests/test_day_01.py`:

```python
def test_part1_example():
    sol = Solution("example.txt")
    result = sol.part1()
    expected = 142  # Set from problem description
    assert result == expected
```

Then run:

```bash
./aoc test 1
```

### Run with Real Input

Once example tests pass:

```bash
./aoc run 1
```

### Submit Answer

Submit your answer to Advent of Code:

```bash
./aoc submit 1 1  # Submit Part 1
```

The script will:
1. Run your solution with real input
2. Show the result and timing
3. Ask for confirmation
4. Submit to AOC
5. Display whether the answer was correct

Output:
```
============================================================
Day 1, Part 1 - Running with real input
============================================================

Result: 54338
⏱️  Execution time: 1.47ms

============================================================
Submit this answer to Advent of Code? [y/N]: y

Submitting answer for Day 1, Part 1...
Answer: 54338

============================================================
✓ CORRECT! That's the right answer!
============================================================
```

## Complete Workflow Example

```bash
# 1. Fetch problem
./aoc init 5

# 2. Implement solution
vim solutions/day_05/solution.py

# 3. Test with example
./aoc run 5 --test

# 4. Update test expectations
vim tests/test_day_05.py

# 5. Run tests
./aoc test 5

# 6. Run with real input
./aoc run 5

# 7. Submit Part 1
./aoc submit 5 1

# 8. Implement Part 2
vim solutions/day_05/solution.py

# 9. Submit Part 2
./aoc submit 5 2
```

## Command Reference

```bash
./aoc init <day>              # Initialize day structure
./aoc run <day> [--test]      # Run both parts
./aoc run <day> <part> [--test]  # Run specific part
./aoc test <day>              # Run pytest tests
./aoc submit <day> <part>     # Submit answer
```

## Utility Functions

The framework includes common utility functions in `lib/utils.py`:

```python
from lib.utils import extract_numbers, create_grid, get_neighbors

# Extract all numbers from a string
nums = extract_numbers("x=5, y=-10")  # [5, -10]

# Create 2D grid
grid = create_grid(["abc", "def"])  # [['a','b','c'], ['d','e','f']]

# Get neighbors (with bounds checking)
neighbors = get_neighbors(x, y, diagonal=True, grid_width=10, grid_height=10)

# Manhattan distance
dist = manhattan_distance(0, 0, 3, 4)  # 7

# Grid transformations
transposed = transpose(grid)
rotated = rotate_90_clockwise(grid)

# Split into chunks
chunks([1,2,3,4,5], 2)  # [[1,2], [3,4], [5]]
```

## Directory Structure

```
python/
├── aoc                    # Main CLI script
├── requirements.txt       # Dependencies
├── .gitignore            # Git ignore rules
├── .session              # Your session token (gitignored)
├── lib/
│   ├── collector.py      # Problem fetching
│   ├── runner.py         # Solution execution with timing
│   ├── submitter.py      # Answer submission
│   └── utils.py          # Helper functions
├── template/
│   ├── solution.py       # Solution template
│   └── test_solution.py  # Test template
├── solutions/            # Your daily solutions
│   └── day_XX/
│       ├── solution.py
│       ├── example.txt
│       └── input.txt     # Gitignored
└── tests/                # pytest tests
    └── test_day_XX.py
```

## Tips

1. **Start with Example**: Always test with `--test` flag first using example input
2. **Read Tests**: The test template includes spots for expected values from the problem
3. **Use Utils**: Check `lib/utils.py` for common operations
4. **Direct Execution**: You can run solutions directly: `python solutions/day_01/solution.py`
5. **Timing**: Use timing output to optimize slow solutions
6. **Rate Limiting**: AOC rate-limits submissions; the framework will warn you

## Troubleshooting

**"Session token not found"**
- Run `./aoc init 1` and follow the prompts to enter your session token

**"Solution file not found"**
- Make sure you ran `./aoc init <day>` first

**"Input file not found"**
- Check that `solutions/day_XX/input.txt` exists
- For test mode, check that `example.txt` exists

**Import errors**
- Make sure you're running from the `python/` directory
- Ensure dependencies are installed: `pip install -r requirements.txt`

**Test failures**
- Update expected values in the test file
- Make sure you're testing with the correct input file

## Contributing

This is a personal framework for Advent of Code 2025. Feel free to adapt it for your own use!

## License

Free to use for Advent of Code participation. Please respect AOC's [usage guidelines](https://adventofcode.com/about).
