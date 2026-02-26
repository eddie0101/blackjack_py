import argparse

from game import run_cmd_line_interface_game


def main() -> None:
    parser = argparse.ArgumentParser(description="Blackjack")
    parser.add_argument(
        "--pygame",
        action="store_true",
        help="Launch a minimal pygame window (learning/demo mode).",
    )
    args = parser.parse_args()

    if args.pygame:
        from ui_pygame import run_pygame_demo

        run_pygame_demo()
        return

    run_cmd_line_interface_game()


if __name__ == "__main__":
    main()

