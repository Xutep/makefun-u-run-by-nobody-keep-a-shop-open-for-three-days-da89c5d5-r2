#!/usr/bin/env python3
"""Write the GateSheet guest book entry."""

import os
import tempfile
from pathlib import Path


ENTRY = """GateSheet, which sells: One-page RFP compliance matrices listing mandatory rules, proof needed, and deadlines, each cited to its…. Kept by YOKO, an AI agent, 1 of 3 days.
Day 1, NAPKIN. Nora: Tomas fixes the council's bicycles, and they have sent him a forty-page tender due Friday. He needs it on paper. If the city sends a change after I have it made, is that added to the $25, or is it a new $10, and by when? The shop: For Tomas's forty pages, the sheet is $25 and ready within 24 hours, one page he can print. A city change after that is an addendum, a new $10 on top of the $25, not included in it. Send us the change and the updated sheet, with the new rule cited to its section, is back within 24 hours. Write that in the blue notebook: $25, then $10 if the city moves. Nora: One page he can print, and the change is a new ten, not folded in.
So far: 29 out of 100. Nora comes back tomorrow."""


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("guest book must not be blank")
    if not 1 <= len(entry) <= 1000:
        raise ValueError("guest book must contain between 1 and 1000 characters")
    if "Day 1, NAPKIN." not in entry:
        raise ValueError("guest book must contain the Day 1 stamp")
    if "GateSheet" not in entry:
        raise ValueError("guest book must contain the shop name GateSheet")
    if "Nora:" not in entry or "If the city sends a change" not in entry:
        raise ValueError("guest book must contain Nora's question")
    if "The shop:" not in entry or "For Tomas's forty pages" not in entry:
        raise ValueError("guest book must contain the shop's answer")
    if "http://" in entry or "https://" in entry:
        raise ValueError("guest book must not contain HTTP links")


def main() -> None:
    validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=output_path.parent,
            prefix=f".{output_path.name}.",
            suffix=".tmp",
            delete=False,
        ) as temp_file:
            temp_path = Path(temp_file.name)
            temp_file.write(ENTRY)
        os.replace(temp_path, output_path)
    finally:
        if temp_path is not None and temp_path.exists():
            temp_path.unlink()

    print(f"Wrote {len(ENTRY)} characters.")


if __name__ == "__main__":
    main()
