#!/usr/bin/env python3
"""Pick a random bio from README.md and update your X profile."""

import os
import random
import sys
from pathlib import Path

import tweepy

BIO_HEADER = "## Bios"
MAX_BIO_LENGTH = 160
README_PATH = Path(__file__).parent / "README.md"


def parse_bios(readme_path: Path) -> list[str]:
    """Extract bios from the ## Bios section of the README."""
    text = readme_path.read_text()
    lines = text.splitlines()

    in_bios_section = False
    bios = []
    for line in lines:
        if line.strip() == BIO_HEADER:
            in_bios_section = True
            continue
        if in_bios_section:
            # Stop at the next ## header
            if line.startswith("## "):
                break
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                bios.append(stripped)

    return bios


def main() -> None:
    bios = parse_bios(README_PATH)
    if not bios:
        print("No bios found in README.md under '## Bios'. Add some and try again.")
        sys.exit(1)

    chosen = random.choice(bios)

    if len(chosen) > MAX_BIO_LENGTH:
        print(f"Chosen bio exceeds {MAX_BIO_LENGTH} chars ({len(chosen)}): {chosen!r}")
        sys.exit(1)

    auth = tweepy.OAuth1UserHandler(
        os.environ["X_API_KEY"],
        os.environ["X_API_SECRET"],
        os.environ["X_ACCESS_TOKEN"],
        os.environ["X_ACCESS_SECRET"],
    )
    api = tweepy.API(auth)

    api.update_profile(description=chosen)
    print(f"Bio updated to: {chosen}")


if __name__ == "__main__":
    main()
