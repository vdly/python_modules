import sys
import typing


def ft_ancient_text() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery ===")

    try:
        print(f"Accessing file '{sys.argv[1]}'")
        f: typing.IO[str] = open(sys.argv[1])
    except OSError as err:
        print(f"Error opening file '{sys.argv[1]}':", err)
    else:
        print("---\n")
        content: str = f.read()
        print(content)
        print("\n---")
        f.close()
        print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    ft_ancient_text()
