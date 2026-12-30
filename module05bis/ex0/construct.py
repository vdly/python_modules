import os
import sys
import site


def construct() -> None:
    in_venv = sys.prefix != sys.base_prefix

    if in_venv:
        print("\nLABORATORY STATUS: The laboratory is sealed\n")
        print("Current Python:", sys.executable)
        print("Virtual Environment:", os.path.basename(sys.prefix))
        print("Environment Path:", sys.prefix)

        print("\nSUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.")

        print("\nReagent installation path:")
        print(site.getsitepackages(), "\n")

    else:
        print("\nLABORATORY STATUS: You are working in the open\n")
        print("Current Python:", sys.executable)
        print("Virtual Environment: None Detected")

        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into hte whole system.")

        print("\nTo seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows")

        print("\nThen run this program again.\n")

if __name__ == "__main__":
    construct()