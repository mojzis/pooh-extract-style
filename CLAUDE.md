# Pooh Style Extractor

This project extracts dialogue, character voice, and narrative style from A.A. Milne's Winnie-the-Pooh books (public domain) to create training data for fine-tuning.

## Quick Start

1. "Download the books and split into chapters"
2. "Extract dialogue from all chapters"  
3. "Run QA on the extractions"
4. "Merge the results"

## What's Here

- `.claude/skills/llm-text-extractor/` — extraction skill (auto-invoked)
- `.claude/agents/` — worker agents (text-extractor, extraction-qa, extraction-judge)
- `data/` — created during extraction

## Output

Final files in `data/extracted/`:
- `all_dialogue.jsonl` — who said what
- `all_characters.jsonl` — actions, thoughts, habits
- `all_narrative.jsonl` — author's distinctive voice
