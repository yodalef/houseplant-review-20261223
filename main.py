import os
from pathlib import Path

ENTRY = (
    "Review: watered me twice, both apologies. Rotated me to the light, "
    "then blocked it with laundry. Promoted the fern. Requesting drought "
    "relief and sole custody of the windowsill."
)
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
