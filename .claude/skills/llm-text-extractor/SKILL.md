---
name: llm-text-extractor
description: Extract dialogue, character voice, and narrative style from books using LLM analysis. Use AUTOMATICALLY when user asks to extract text from literature, prepare fine-tuning data from books, analyze character voice or dialogue patterns, or process Project Gutenberg texts. Outputs structured JSONL.
allowed-tools: Read, Bash, Glob, Write
---

# LLM Text Extractor

Extract structured style data from books using LLM analysis.

## Workflow

### 1. Setup (run once)
```bash
python .claude/skills/llm-text-extractor/scripts/01_download.py
python .claude/skills/llm-text-extractor/scripts/02_split_chapters.py
```

### 2. Extract
Tell Claude Code what to extract. It will automatically:
- Use parallel tasks (4 at a time) for each chunk
- Delegate to `@text-extractor` agent in isolated contexts
- Write JSONL to `data/extracted/`

Example prompts:
- "Extract all dialogue from the Pooh chapters"
- "Extract character moments from data/chapters/"
- "Get narrative style examples from winnie_the_pooh"

### 3. QA (automatic after extraction)
```bash
python .claude/skills/llm-text-extractor/scripts/04_mechanical_qa.py
```

Then: "Verify the extracted dialogue using @extraction-qa"

Disputes go to `@extraction-judge` automatically.

### 4. Merge
```bash
python .claude/skills/llm-text-extractor/scripts/03_merge_outputs.py
```

## Extraction Types

| Ask for | Agent uses | Output |
|---------|-----------|--------|
| "dialogue" | references/dialogue_prompt.md | character, dialogue, context, emotion |
| "character moments" | references/character_prompt.md | character, passage, type, reveals |
| "narrative style" | references/narrative_prompt.md | passage, technique, voice |

## Directory Structure

```
data/
├── raw/           # Downloaded books
├── chapters/      # Split chunks
├── extracted/     # JSONL outputs
└── qa/            # QA reports
```

## Chunk Size

Default splits by chapter. For smaller chunks:
```bash
python scripts/02_split_chapters.py --max-words 2000
```

## Adding Books

Edit `scripts/01_download.py` to add Gutenberg URLs, then update character names in `references/dialogue_prompt.md`.
