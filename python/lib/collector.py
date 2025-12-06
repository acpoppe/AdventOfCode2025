"""Problem collection from Advent of Code website."""
import sys
from pathlib import Path
import requests
from bs4 import BeautifulSoup
import shutil


def load_session() -> str:
    """Load session token from .session file or prompt user."""
    session_file = Path(__file__).parent.parent / ".session"

    if not session_file.exists():
        print("=" * 60)
        print("Session token not found!")
        print("=" * 60)
        print("\nTo get your session token:")
        print("1. Go to https://adventofcode.com and log in")
        print("2. Open browser developer tools (F12)")
        print("3. Go to Application/Storage -> Cookies")
        print("4. Find the 'session' cookie value")
        print("5. Copy the long string (not the whole cookie, just the value)")
        print()

        session = input("Paste your session token here: ").strip()

        if not session:
            print("Error: Empty session token provided")
            sys.exit(1)

        # Save for future use
        session_file.write_text(session)
        print(f"\n✓ Session token saved to {session_file}")
        print()

    return session_file.read_text().strip()


def fetch_problem(day: int, year: int = 2025) -> dict:
    """
    Fetch problem description and example from Advent of Code.

    Returns:
        dict with keys: title, description_html, example_input
    """
    session = load_session()
    url = f"https://adventofcode.com/{year}/day/{day}"

    print(f"Fetching problem from {url}...")

    try:
        response = requests.get(
            url,
            cookies={"session": session},
            headers={"User-Agent": "AOC-CLI by github.com/yourname"}
        )
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching problem: {e}")
        sys.exit(1)

    soup = BeautifulSoup(response.text, "lxml")

    # Extract title
    title_elem = soup.find("h2")
    if title_elem:
        # Remove "--- " and " ---" wrappers
        title = title_elem.text.strip().strip("-").strip()
    else:
        title = f"Day {day}"

    # Extract problem description
    description = soup.find("article", class_="day-desc")
    if not description:
        print("Warning: Could not find problem description")
        description_html = ""
    else:
        description_html = str(description)

    # Try to find example input in <pre><code> blocks
    example_input = ""
    code_blocks = soup.find_all("pre")
    if code_blocks:
        # Usually the first code block after the problem description is the example
        example_input = code_blocks[0].text.strip()

    print(f"✓ Found: {title}")

    return {
        "title": title,
        "description_html": description_html,
        "example_input": example_input
    }


def fetch_input(day: int, year: int = 2025) -> str:
    """Fetch real puzzle input from Advent of Code."""
    session = load_session()
    url = f"https://adventofcode.com/{year}/day/{day}/input"

    print(f"Fetching puzzle input...")

    try:
        response = requests.get(
            url,
            cookies={"session": session},
            headers={"User-Agent": "AOC-CLI by github.com/yourname"}
        )
        response.raise_for_status()

        puzzle_input = response.text.rstrip('\n')  # Remove trailing newline only
        print(f"✓ Puzzle input fetched ({len(puzzle_input)} bytes)")

        return puzzle_input

    except requests.RequestException as e:
        print(f"Error fetching input: {e}")
        sys.exit(1)


def create_day_structure(day: int, year: int = 2025):
    """
    Create directory structure for a day and populate with templates.

    Creates:
        - solutions/day_XX/
        - solutions/day_XX/solution.py (from template)
        - solutions/day_XX/example.txt
        - solutions/day_XX/input.txt
        - tests/test_day_XX.py (from template)
    """
    base_dir = Path(__file__).parent.parent
    day_dir = base_dir / "solutions" / f"day_{day:02d}"
    test_file = base_dir / "tests" / f"test_day_{day:02d}.py"

    # Fetch problem data
    problem = fetch_problem(day, year)
    puzzle_input = fetch_input(day, year)

    # Create solution directory
    day_dir.mkdir(parents=True, exist_ok=True)
    print(f"✓ Created {day_dir}")

    # Copy and customize solution template
    template_solution = base_dir / "template" / "solution.py"
    solution_file = day_dir / "solution.py"

    if template_solution.exists():
        template_content = template_solution.read_text()
        # Replace placeholders
        customized = template_content.replace("{N}", str(day))
        customized = customized.replace("{Title}", problem["title"])
        solution_file.write_text(customized)
        print(f"✓ Created {solution_file}")
    else:
        print(f"Warning: Template not found at {template_solution}")

    # Save example input
    example_file = day_dir / "example.txt"
    if problem["example_input"]:
        example_file.write_text(problem["example_input"])
        print(f"✓ Created {example_file}")
    else:
        example_file.write_text("# TODO: Add example input from problem description")
        print(f"⚠  Created {example_file} (no example found, please fill manually)")

    # Save puzzle input
    input_file = day_dir / "input.txt"
    input_file.write_text(puzzle_input)
    print(f"✓ Created {input_file}")

    # Copy and customize test template
    template_test = base_dir / "template" / "test_solution.py"

    if template_test.exists():
        template_content = template_test.read_text()
        # Replace placeholders
        customized = template_content.replace("{N}", str(day))
        customized = customized.replace("{N:02d}", f"{day:02d}")
        test_file.write_text(customized)
        print(f"✓ Created {test_file}")
    else:
        print(f"Warning: Test template not found at {template_test}")

    print()
    print("=" * 60)
    print(f"✓ Day {day} initialized successfully!")
    print("=" * 60)
    print(f"\nNext steps:")
    print(f"1. Review example input: {example_file}")
    print(f"2. Implement solution: {solution_file}")
    print(f"3. Test with example: ./aoc run {day} --test")
    print(f"4. Run pytest: ./aoc test {day}")
    print(f"5. Run with real input: ./aoc run {day}")
    print(f"6. Submit: ./aoc submit {day} 1")
    print()


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m lib.collector <day> [year]")
        sys.exit(1)

    day = int(sys.argv[1])
    year = int(sys.argv[2]) if len(sys.argv) > 2 else 2025

    if not (1 <= day <= 25):
        print("Error: Day must be between 1 and 25")
        sys.exit(1)

    create_day_structure(day, year)


if __name__ == "__main__":
    main()
