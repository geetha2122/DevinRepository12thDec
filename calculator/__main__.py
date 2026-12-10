"""Entry point: ``python -m calculator``.

Usage:
    python -m calculator            Launch the GUI (falls back to the CLI).
    python -m calculator --cli      Launch the interactive CLI.
    python -m calculator "2+3*4"    Evaluate a single expression and print it.
"""

import sys

from .cli import evaluate_one, main as cli_main


def main() -> int:
    args = sys.argv[1:]
    if args and args[0] == "--cli":
        return cli_main()
    if args:
        return evaluate_one(" ".join(args))
    try:
        from .gui import run_gui
    except ImportError:
        print("GUI unavailable (tkinter not installed); starting CLI.\n")
        return cli_main()
    try:
        run_gui()
    except Exception as exc:
        # Headless environment (no display) — fall back to the CLI.
        print(f"GUI unavailable ({exc}); starting CLI.\n")
        return cli_main()
    return 0


if __name__ == "__main__":
    sys.exit(main())
