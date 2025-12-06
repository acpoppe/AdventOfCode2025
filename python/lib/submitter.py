"""Answer submission to Advent of Code."""
import sys
import time
from pathlib import Path
import requests
from bs4 import BeautifulSoup
from lib.collector import load_session
from lib.runner import load_solution_module


def parse_submission_response(html: str) -> dict:
    """
    Parse the response HTML from AOC after submitting an answer.

    Returns:
        dict with keys: status, message
        status can be: "correct", "incorrect", "rate_limited", "already_completed", "unknown"
    """
    soup = BeautifulSoup(html, "lxml")
    article = soup.find("article")

    if not article:
        return {"status": "unknown", "message": "Could not parse response"}

    text = article.text.strip()

    # Check for different response types
    if "That's the right answer" in text:
        return {"status": "correct", "message": text}
    elif "That's not the right answer" in text:
        return {"status": "incorrect", "message": text}
    elif "You gave an answer too recently" in text:
        return {"status": "rate_limited", "message": text}
    elif "Did you already complete it" in text or "You don't seem to be solving" in text:
        return {"status": "already_completed", "message": text}
    else:
        return {"status": "unknown", "message": text}


def submit_answer(day: int, part: int, answer: str, year: int = 2025) -> dict:
    """
    Submit an answer to Advent of Code.

    Args:
        day: Day number (1-25)
        part: Part number (1 or 2)
        answer: The answer to submit
        year: Year (default 2025)

    Returns:
        dict with submission result
    """
    if answer is None:
        print("Error: Cannot submit None as an answer")
        print("Make sure your solution returns a value")
        sys.exit(1)

    session = load_session()
    url = f"https://adventofcode.com/{year}/day/{day}/answer"

    print(f"\nSubmitting answer for Day {day}, Part {part}...")
    print(f"Answer: {answer}")
    print()

    # Submit the answer
    try:
        response = requests.post(
            url,
            data={"level": part, "answer": answer},
            cookies={"session": session},
            headers={"User-Agent": "AOC-CLI by github.com/yourname"}
        )
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error submitting answer: {e}")
        sys.exit(1)

    # Parse response
    result = parse_submission_response(response.text)

    # Display result with formatting
    print("=" * 60)

    if result["status"] == "correct":
        print("✓ CORRECT! That's the right answer!")
        print("=" * 60)
        print("\n" + result["message"])
        print()
    elif result["status"] == "incorrect":
        print("✗ INCORRECT - That's not the right answer")
        print("=" * 60)
        print("\n" + result["message"])
        print()
    elif result["status"] == "rate_limited":
        print("⏸  RATE LIMITED - Please wait before submitting again")
        print("=" * 60)
        print("\n" + result["message"])
        print()
    elif result["status"] == "already_completed":
        print("ℹ  ALREADY COMPLETED")
        print("=" * 60)
        print("\n" + result["message"])
        print()
    else:
        print("? UNKNOWN RESPONSE")
        print("=" * 60)
        print("\n" + result["message"])
        print()

    return result


def run_and_submit(day: int, part: int, year: int = 2025):
    """
    Run the solution and submit the answer in one step.

    This will:
    1. Load and run the solution with real input
    2. Display the result with timing
    3. Ask for confirmation
    4. Submit the answer to AOC
    """
    if not (1 <= day <= 25):
        print("Error: Day must be between 1 and 25")
        sys.exit(1)

    if part not in (1, 2):
        print("Error: Part must be 1 or 2")
        sys.exit(1)

    # Load solution module
    try:
        module = load_solution_module(day)
        Solution = module.Solution
    except Exception as e:
        print(f"Error loading solution: {e}")
        sys.exit(1)

    # Run solution with real input
    print(f"\n{'=' * 60}")
    print(f"Day {day}, Part {part} - Running with real input")
    print(f"{'=' * 60}\n")

    try:
        sol = Solution("input.txt")
        method = getattr(sol, f"part{part}", None)

        if method is None:
            print(f"Error: part{part}() method not found in solution")
            sys.exit(1)

        # Time the execution
        start_time = time.perf_counter()
        result = method()
        elapsed = time.perf_counter() - start_time

        if result is None:
            print(f"Error: part{part}() returned None")
            print("Make sure your solution returns a value")
            sys.exit(1)

        # Import format_timing from runner
        from lib.runner import format_timing

        print(f"Result: {result}")
        print(f"⏱️  Execution time: {format_timing(elapsed)}")
        print()

    except Exception as e:
        print(f"Error running solution: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

    # Ask for confirmation
    print("=" * 60)
    response = input("Submit this answer to Advent of Code? [y/N]: ").strip().lower()

    if response not in ('y', 'yes'):
        print("Submission cancelled.")
        sys.exit(0)

    # Submit the answer
    submit_answer(day, part, str(result), year)


def main():
    """CLI entry point."""
    if len(sys.argv) < 3:
        print("Usage: python -m lib.submitter <day> <part>")
        print("\nExample:")
        print("  python -m lib.submitter 1 1")
        sys.exit(1)

    day = int(sys.argv[1])
    part = int(sys.argv[2])

    run_and_submit(day, part)


if __name__ == "__main__":
    main()
