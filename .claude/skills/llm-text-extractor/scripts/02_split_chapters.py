#!/usr/bin/env python3
"""Split books into chunks for processing.

Usage:
    python 02_split_chapters.py              # Split by chapter
    python 02_split_chapters.py --max-words 2000  # Split into ~2000 word chunks
"""

import argparse
import re
from pathlib import Path

RAW_DIR = Path("data/raw")
CHUNKS_DIR = Path("data/chapters")


def strip_gutenberg_boilerplate(text: str) -> str:
    """Remove Project Gutenberg header and footer."""
    start_markers = [
        "*** START OF THE PROJECT GUTENBERG",
        "***START OF THE PROJECT GUTENBERG",
    ]
    for marker in start_markers:
        if marker in text:
            text = text.split(marker, 1)[1]
            # Skip past the marker line
            text = text.split("\n", 1)[1] if "\n" in text else text
            break

    end_markers = [
        "*** END OF THE PROJECT GUTENBERG",
        "***END OF THE PROJECT GUTENBERG",
        "End of the Project Gutenberg",
    ]
    for marker in end_markers:
        if marker in text:
            text = text.split(marker, 1)[0]
            break

    return text.strip()


def split_by_chapter(text: str, book_name: str) -> list[tuple[str, str]]:
    """Split by chapter markers."""
    # Handle chapter markers with optional leading whitespace
    pattern = r"\n(?=\s*CHAPTER\s+[IVXLC]+\b)"
    parts = re.split(pattern, text, flags=re.IGNORECASE)

    chunks = []

    # First part might be introduction
    if parts[0].strip() and len(parts[0].strip()) > 500:
        chunks.append((f"{book_name}_intro", parts[0].strip()))

    chapter_num = 1
    for part in parts[1:]:
        content = part.strip()
        if content:
            chunk_id = f"{book_name}_ch{chapter_num:02d}"
            chunks.append((chunk_id, content))
            chapter_num += 1

    return chunks


def split_by_words(text: str, book_name: str, max_words: int) -> list[tuple[str, str]]:
    """Split into chunks of approximately max_words."""
    paragraphs = text.split("\n\n")
    chunks = []
    current_chunk = []
    current_words = 0
    chunk_num = 1

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue

        para_words = len(para.split())

        # If adding this paragraph exceeds limit, save current chunk
        if current_words + para_words > max_words and current_chunk:
            chunk_id = f"{book_name}_chunk{chunk_num:03d}"
            chunks.append((chunk_id, "\n\n".join(current_chunk)))
            current_chunk = []
            current_words = 0
            chunk_num += 1

        current_chunk.append(para)
        current_words += para_words

    # Don't forget the last chunk
    if current_chunk:
        chunk_id = f"{book_name}_chunk{chunk_num:03d}"
        chunks.append((chunk_id, "\n\n".join(current_chunk)))

    return chunks


def process_book(book_path: Path, max_words: int | None):
    """Process a single book file."""
    book_name = book_path.stem
    print(f"\n📖 {book_name}")

    text = book_path.read_text(encoding="utf-8")
    text = strip_gutenberg_boilerplate(text)

    if max_words:
        chunks = split_by_words(text, book_name, max_words)
        print(f"   Split into {len(chunks)} chunks (~{max_words} words each)")
    else:
        chunks = split_by_chapter(text, book_name)
        print(f"   Split into {len(chunks)} chapters")

    for chunk_id, content in chunks:
        output_path = CHUNKS_DIR / f"{chunk_id}.txt"
        output_path.write_text(content, encoding="utf-8")
        word_count = len(content.split())
        print(f"   ✓ {chunk_id} ({word_count} words)")


def main():
    parser = argparse.ArgumentParser(description="Split books into chunks")
    parser.add_argument(
        "--max-words",
        type=int,
        help="Split into chunks of approximately this many words (default: split by chapter)",
    )
    args = parser.parse_args()

    CHUNKS_DIR.mkdir(parents=True, exist_ok=True)

    book_files = list(RAW_DIR.glob("*.txt"))
    if not book_files:
        print(f"No books found in {RAW_DIR}/")
        print("Run 01_download.py first!")
        return

    for book_path in book_files:
        process_book(book_path, args.max_words)

    total = len(list(CHUNKS_DIR.glob("*.txt")))
    print(f"\n✓ {total} chunks ready in {CHUNKS_DIR}/")


if __name__ == "__main__":
    main()
