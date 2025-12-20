#!/usr/bin/env python3
"""Download books from Project Gutenberg."""

import urllib.request
from pathlib import Path

# Add more books here as needed
BOOKS = {
    "winnie_the_pooh": "https://www.gutenberg.org/cache/epub/67098/pg67098.txt",
    "house_at_pooh_corner": "https://www.gutenberg.org/cache/epub/73011/pg73011.txt",
}

OUTPUT_DIR = Path("data/raw")


def download_books():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for name, url in BOOKS.items():
        output_path = OUTPUT_DIR / f"{name}.txt"

        if output_path.exists():
            print(f"✓ {name} already exists")
            continue

        print(f"↓ Downloading {name}...")
        try:
            urllib.request.urlretrieve(url, output_path)
            size_kb = output_path.stat().st_size / 1024
            print(f"✓ Saved {name} ({size_kb:.1f} KB)")
        except Exception as e:
            print(f"✗ Failed to download {name}: {e}")


if __name__ == "__main__":
    download_books()
    print(f"\nBooks saved to {OUTPUT_DIR}/")
