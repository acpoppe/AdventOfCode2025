"""Solution runner with timing."""
import sys
import time
from pathlib import Path
import importlib.util


def format_timing(seconds: float) -> str:
    """Format timing in appropriate unit (μs, ms, or s)."""
    if seconds < 0.001:  # Less than 1ms
        return f"{seconds * 1_000_000:.2f}μs"
    elif seconds < 1:  # Less than 1s
        return f"{seconds * 1_000:.2f}ms"
    else:
        return f"{seconds:.2f}s"


def load_solution_module(day: int):
    """Dynamically load solution module for a given day."""
    base_dir = Path(__file__).parent.parent
    solution_file = base_dir / "solutions" / f"day_{day:02d}" / "solution.py"

    if not solution_file.exists():
        print(f"Error: Solution file not found: {solution_file}")
        print(f"\nDid you run './aoc init {day}' first?")
        sys.exit(1)

    # Load module dynamically
    spec = importlib.util.spec_from_file_location(f"day_{day:02d}", solution_file)
    if spec is None or spec.loader is None:
        print(f"Error: Could not load solution module from {solution_file}")
        sys.exit(1)

    module = importlib.util.module_from_spec(spec)
    sys.modules[f"day_{day:02d}"] = module
    spec.loader.exec_module(module)

    return module


def run_solution(day: int, part: int = None, test: bool = False):
    """
    Run solution for a given day and part.

    Args:
        day: Day number (1-25)
        part: Part number (1 or 2), or None to run both
        test: If True, use example.txt; otherwise use input.txt
    """
    if not (1 <= day <= 25):
        print("Error: Day must be between 1 and 25")
        sys.exit(1)

    if part is not None and part not in (1, 2):
        print("Error: Part must be 1 or 2")
        sys.exit(1)

    # Load solution module
    try:
        module = load_solution_module(day)
        Solution = module.Solution
    except Exception as e:
        print(f"Error loading solution: {e}")
        sys.exit(1)

    # Determine input file
    input_file = "example.txt" if test else "input.txt"
    mode = "test" if test else "real"

    print(f"\n{'=' * 60}")
    print(f"Day {day} - {mode.upper()} mode")
    print(f"{'=' * 60}\n")

    # Create solution instance
    try:
        sol = Solution(input_file)
    except FileNotFoundError as e:
        print(f"Error: Input file not found: {e}")
        if test:
            print(f"\nMake sure example.txt exists in solutions/day_{day:02d}/")
        sys.exit(1)
    except Exception as e:
        print(f"Error initializing solution: {e}")
        sys.exit(1)

    # Run requested part(s)
    parts_to_run = [part] if part else [1, 2]

    for p in parts_to_run:
        method = getattr(sol, f"part{p}", None)

        if method is None:
            print(f"Error: part{p}() method not found in solution")
            continue

        try:
            # Time the execution
            start = time.perf_counter()
            result = method()
            end = time.perf_counter()

            elapsed = end - start

            # Display result
            print(f"Part {p}: {result}")
            print(f"  ⏱️  Execution time: {format_timing(elapsed)}")

            if p < parts_to_run[-1]:
                print()  # Blank line between parts

        except NotImplementedError:
            print(f"Part {p}: Not yet implemented")
        except Exception as e:
            print(f"Part {p}: Error during execution")
            print(f"  ✗ {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()

    print()


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m lib.runner <day> [part] [--test]")
        print("\nExamples:")
        print("  python -m lib.runner 1           # Run both parts with real input")
        print("  python -m lib.runner 1 --test    # Run both parts with example input")
        print("  python -m lib.runner 1 1         # Run part 1 with real input")
        print("  python -m lib.runner 1 2 --test  # Run part 2 with example input")
        sys.exit(1)

    day = int(sys.argv[1])
    part = None
    test = "--test" in sys.argv

    # Check if part number is specified
    for arg in sys.argv[2:]:
        if arg.isdigit():
            part = int(arg)
            break

    run_solution(day, part, test)


if __name__ == "__main__":
    main()
