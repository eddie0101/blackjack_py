import argparse

from game import run_cmd_line_interface_game


def main() -> None:
    parser = argparse.ArgumentParser(description="Blackjack")
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--pygame",
        action="store_true",
        help="Launch the pygame window (default).",
    )
    mode_group.add_argument(
        "--cli",
        action="store_true",
        help="Run the command-line interface version.",
    )
    args = parser.parse_args()

    if args.cli:
        run_cmd_line_interface_game()
        return

    # Default to pygame when launched without arguments (e.g. VS Code "Run Python File").
    # Keep --pygame for explicitness/backwards compatibility.
    from ui_pygame import run_pygame_demo

    run_pygame_demo()
    return



if __name__ == "__main__":
    main()

