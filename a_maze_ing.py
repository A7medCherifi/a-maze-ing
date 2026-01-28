from src.maze.build_maze import main_curses
from src.maze import Pattern42
import curses
import sys
import traceback

def main():
    """Run the maze generator."""
    config_file = sys.argv[1]
    try:
        print(f"Loading config from: {config_file}")
        print("Starting maze generator...")

        # Pass config_file to main_curses
        curses.wrapper(main_curses, config_file)

    except Pattern42 as e:
        print(f"Pattern42 Error: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nExited by user.")
        sys.exit(0)
    except FileNotFoundError as e:
        print(f"File not found: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nError occurred: {e}")
        print("\nFull traceback:")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
