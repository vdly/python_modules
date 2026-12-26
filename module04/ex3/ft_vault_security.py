# 0 = read, 1 = write

def secure_archive(
    file: str, action: int = 0, content: str = ""
) -> tuple[bool, str]:
    try:
        if action == 0:
            with open(file, "r") as f:
                return (True, f.read())
        elif action == 1:
            with open(file, "w") as f:
                f.write(content)
                return (True, "Content successfully written to file")
        return (False, "Invalid action")
    except OSError as err:
        return (False, str(err))


def ft_vault_security() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("inaccessible.txt"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    print(secure_archive("ancient_fragment.txt"))

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("test.txt", 1, "hello"))


if __name__ == "__main__":
    ft_vault_security()
