"""Day 2 Verification Script — Adobe India Challenge 2 (Week 1).

Demonstrates creating and executing a standalone Python script and
verifying the active Python runtime environment.
"""

import platform
import sys


def main() -> None:
    print("=" * 56)
    print("Adobe India Hackathon / Student Challenges — Challenge 2")
    print("Domain 2: Software Development & Cloud Technologies")
    print("Week 1 | Day 2: Environment & Runtime Verification")
    print("=" * 56)
    print(f"Python Version    : {sys.version.splitlines()[0]}")
    print(f"Executable Path   : {sys.executable}")
    print(f"Operating System  : {platform.platform()}")
    print(f"Architecture      : {platform.machine()}")
    print("Status            : Python runtime executed successfully!")
    print("=" * 56)


if __name__ == "__main__":
    main()
