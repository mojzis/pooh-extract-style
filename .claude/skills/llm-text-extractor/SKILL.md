---
name: llm-text-extractor
description: Extract dialogue, character voice, and narrative style from books. Use AUTOMATICALLY when asked to extract text from literature, prepare fine-tuning data from books, analyze dialogue or character patterns, or process Project Gutenberg texts.
allowed-tools: Read, Bash, Write
---

# LLM Text Extractor

Extracts structured data from books using parallel agents.

## Workflow

### 1. Setup
```bash
python .claude/skills/llm-text-extractor/scripts/01_download.py
python .claude/skills/llm-text-extractor/scripts/02_split_chapters.py
```

### 2. Extract

Use parallel tasks with `@text-extractor` agent:

```
For each file in data/chapters/:
  - Spawn @text-extractor with file={path}, type={dialogue|character|narrative}, output=data/extracted/{type}_{name}.jsonl
  - Run 4 in parallel
```

### 3. QA

First, mechanical checks:
```bash
python .claude/skills/llm-text-extractor/scripts/04_mechanical_qa.py
```

Then, use `@extraction-qa` agent on each extracted file:
```
@extraction-qa extracted=data/extracted/dialogue_ch01.jsonl source=data/chapters/winnie_the_pooh_ch01.txt
```

If disputes exist, use `@extraction-judge` to resolve.

### 4. Merge
```bash
python .claude/skills/llm-text-extractor/scripts/03_merge_outputs.py
```

## Extraction Types

| Type | What it extracts |
|------|------------------|
| dialogue | Who said what, with emotion and context |
| character | Actions, thoughts, habits that reveal personality |
| narrative | Author's distinctive voice and techniques |

## Outputs

```
data/extracted/
├── dialogue_*.jsonl      → all_dialogue.jsonl
├── characters_*.jsonl    → all_characters.jsonl
└── narrative_*.jsonl     → all_narrative.jsonl
```
