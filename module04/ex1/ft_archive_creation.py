import sys
import typing


def ft_archive_creation() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")

    try:
        print(f"Accessing file '{sys.argv[1]}'")
        f: typing.IO[str] = open(sys.argv[1])
    except OSError as err:
        print(f"Error opening file '{sys.argv[1]}':", err)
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
    f1: typing.IO[str] = open(sys.argv[1])
    content1: str = f1.read()
    new = ""
    for line in content1.splitlines():
        new += line + "#\n"
    print(new)
    print("---")
    f1.close()

    new_file = input("Enter new file name (or empty): ")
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
            print(f"Error opening file '{new_file}':", err)
            print("Data not saved.")
        else:
            print(f"Data saved in file '{new_file}'.")


if __name__ == "__main__":
    ft_archive_creation()
