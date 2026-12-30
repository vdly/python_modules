import importlib


reagents: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready"
}


def loading() -> None:
    print("\nREAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:\n")

    all_present = True
    for pack, desc in reagents.items():
        try:
            module = importlib.import_module(pack)
            version = module.__version__
            print(f"[OK] {pack} ({version}) - {desc}")
        except ModuleNotFoundError:
            print(f"[KO] {pack} - missing")
            all_present = False
    print(
        "\npip vs Poetry:\n   requirements.txt declares what to install; "
        "pip resolves it at install time.\n"
        "   pyproject.toml declares the same constraints, and Poetry pins the "
        "resolved\n   versions in poetry.lock so every install is identical."
    )

    if all_present:
        print("\nAll reagents present and accounted for.")
    else:
        print("\nSome reagents are missing!")
        print("\n - pip: pip install -r ex0/requirements.txt")
        print(" - Poetry: poetry install")

if __name__ == "__main__":
    loading()