# Pooh Style Extractor

Extract dialogue, character voice, and narrative style from A.A. Milne's Winnie-the-Pooh books to create fine-tuning training data.

## Commands

Just tell me what you want:

- "Download the books and split into chapters"
- "Extract dialogue from all chapters"
- "Extract character moments"
- "Run QA on the extractions"
- "Merge everything"

## How It Works

1. **Extraction** — I spawn `@text-extractor` agents (4 parallel) with isolated contexts
2. **QA** — Python checks + `@extraction-qa` samples 30% + `@extraction-judge` for disputes
3. **Output** — JSONL files in `data/extracted/`

## Final Outputs

- `all_dialogue.jsonl` — who said what, with emotion
- `all_characters.jsonl` — actions, thoughts, habits  
- `all_narrative.jsonl` — author's distinctive voice
