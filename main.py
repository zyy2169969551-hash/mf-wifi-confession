"""The router finally confesses why it dies during the movie."""

import os
from pathlib import Path

CONFESSION = (
    "I die during your movie because you named me 'Pretty Fly for a Wi-Fi' "
    "in 2016 and I have been waiting a decade for you to apologize."
)
CEILING = 280


def confess() -> str:
    length = len(CONFESSION)
    if length > CEILING:
        raise ValueError(f"confession is {length} chars, ceiling {CEILING}")
    if "Pretty Fly for a Wi-Fi" not in CONFESSION:
        raise ValueError("the SSID is the whole grievance; keep it")
    return CONFESSION


def main() -> None:
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(confess() + "\n", encoding="utf-8")
    print(confess())


if __name__ == "__main__":
    main()
