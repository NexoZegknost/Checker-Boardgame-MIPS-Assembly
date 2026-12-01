"""Finding MARS and running the game on a file of answers.

Shared by tests/test_games.py and scripts/gui.py.
"""
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"


def find_jar():
    """MARS_JAR if set, otherwise the first Mars*.jar in tools/, src/ or the repo root."""
    if os.environ.get("MARS_JAR"):
        return Path(os.environ["MARS_JAR"])
    for folder in (ROOT / "tools", SRC, ROOT):
        jars = sorted(folder.glob("Mars*.jar"))
        if jars:
            return jars[0]
    raise FileNotFoundError("Mars.jar not found: put it in tools/ or set MARS_JAR")


def run_game(input_path, timeout=30):
    """Feed input_path to the game and return what it printed.

    MARS prints one extra newline when the program exits; it is dropped so the
    text lines up with expected.txt. Raises subprocess.TimeoutExpired.
    """
    with open(input_path) as stdin:
        result = subprocess.run(
            ["java", "-jar", str(find_jar()), "nc", "sm", "p", "main.asm"],
            cwd=SRC, stdin=stdin, capture_output=True, text=True, timeout=timeout,
        )
    output = result.stdout
    return output[:-1] if output.endswith("\n\n") else output
