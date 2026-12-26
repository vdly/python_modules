import sys
import typing


def ft_steam_management() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")

    try:
        print(f"Accessing file '{sys.argv[1]}'")
        f: typing.IO[str] = open(sys.argv[1])
    except OSError as err:
        print(f"[STDERR] Error opening file '{sys.argv[1]}': {err}",
              file=sys.stderr)
        return
    else:
        print("---\n")
        content: str = f.read()
        print(content)
        print("\n---")
        f.close()
        print(f"File '{sys.argv[1]}' closed.")

    print("\nTransform data:")
    print("---\n")
    new = ""
    for line in content.splitlines():
        new += line + "#\n"
    print(new)
    print("---")

    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    new_file = sys.stdin.readline()
    new_file = new_file.replace("\n", "")

    if not new_file:
        print("Not saving data.")
        return
    else:
        print(f"Saving data to '{new_file}'")
        try:
            result: typing.IO[str] = open(new_file, "w")
            result.write(new)
            result.close()
        except OSError as err:
            print(f"[STDERR] Error opening file '{new_file}': {err}",
                  file=sys.stderr)
            print("Data not saved.")
        else:
            print(f"Data saved in file '{new_file}'.")


if __name__ == "__main__":
    ft_steam_management()
