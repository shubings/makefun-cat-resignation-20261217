"""The cat's one-line resignation: deterministic, stdlib only."""
import os
from pathlib import Path

CAP = 200
# Sharpened: formal resignation, grievances itemized like a tiny manager.
ENTRY = "I hereby resign as household supervisor: dinner was four minutes late, my box is beneath me, and you keep closing doors I needed open for no reason."
assert 1 <= len(ENTRY) <= CAP, len(ENTRY)


def candidate_paths():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    payload = ENTRY + "\n"
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
