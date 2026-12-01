"""Whole games played through the program as it starts, compared character by
character with tests/games/<name>/expected.txt.

    python -m pytest tests -v

The output of each run is kept in tests/games/<name>/output_mips.txt.
"""
import difflib
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from mars import run_game  # noqa: E402

GAMES = Path(__file__).resolve().parent / "games"
MAX_DIFF_LINES = 40


def game_dirs():
    return sorted(p for p in GAMES.iterdir() if (p / "input.txt").is_file())


@pytest.mark.parametrize("game", game_dirs(), ids=lambda p: p.name)
def test_game(game):
    output_path = game / "output_mips.txt"
    try:
        output = run_game(game / "input.txt")
    except subprocess.TimeoutExpired as exc:
        partial = exc.stdout.decode(errors="replace") if isinstance(exc.stdout, bytes) else exc.stdout
        output_path.write_text(partial or "")
        pytest.fail(f"MARS timed out, partial output in {output_path}")
    output_path.write_text(output)

    expected = (game / "expected.txt").read_text()
    if output == expected:
        return
    diff = list(difflib.unified_diff(
        expected.splitlines(), output.splitlines(),
        "expected.txt", "output_mips.txt", lineterm="",
    ))
    shown = diff[:MAX_DIFF_LINES]
    if len(diff) > MAX_DIFF_LINES:
        shown.append(f"... {len(diff) - MAX_DIFF_LINES} more diff lines")
    pytest.fail(f"Output differs, see {output_path}\n" + "\n".join(shown), pytrace=False)
