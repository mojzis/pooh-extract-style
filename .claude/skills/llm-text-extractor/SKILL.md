---
name: llm-text-extractor
description: Extract dialogue, character voice, and narrative style from books using LLM analysis. Use when processing public domain literature for fine-tuning data, style analysis, or character voice extraction. Works with any plain text book, outputs structured JSONL. Designed for Claude Code with subagent architecture to preserve context.
---

# LLM Text Extractor

Extract structured style data from books using LLM analysis, not regex.

## When to Use

- Extracting dialogue with speaker attribution
- Capturing character voice patterns for fine-tuning
- Analyzing narrative style and authorial voice
- Preparing training data from literature

## Architecture

This skill uses **subagents** to preserve the main context window:

```
                    ┌─────────────────┐
                    │  Main Agent     │
                    │  (orchestrator) │
                    └────────┬────────┘
                             │
         ┌───────────────────┼───────────────────┐
         ▼                   ▼                   ▼
   ┌───────────┐       ┌───────────┐       ┌───────────┐
   │ Extractor │       │ Extractor │       │ Extractor │  (parallel)
   │ chunk 1   │       │ chunk 2   │       │ chunk N   │
   └─────┬─────┘       └─────┬─────┘       └─────┬─────┘
         │                   │                   │
         └───────────────────┴───────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Mechanical QA  │  (Python script)
                    │  JSON, fields,  │
                    │  char names     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  LLM QA Agent   │  (30% sample)
                    │  attribution    │
                    │  verification   │
                    └────────┬────────┘
                             │
              ┌──────────────┴──────────────┐
              │                             │
              ▼                             ▼
        ✓ Verified                   ┌─────────────┐
                                     │ Judge Agent │
                                     │ (disputes)  │
                                     └──────┬──────┘
                                            │
                              ┌─────────────┼─────────────┐
                              ▼             ▼             ▼
                         ✓ Accept    Flag for fix   Prompt issue
```

The main agent never loads book text directly. Subagents do the heavy lifting in isolated contexts.

**Agents** (copy to `~/.claude/agents/` or `.claude/agents/`):
- `text-extractor.md` — extraction worker
- `extraction-qa.md` — verification (30% sample)  
- `extraction-judge.md` — dispute resolution

## Quick Start

### 1. Setup
```bash
python scripts/01_download.py
python scripts/02_split_chapters.py
```

### 2. Extract (using subagents)

Say to Claude Code:
```
Use 4 parallel tasks to extract dialogue from each chapter file in data/chapters/.
For each chapter, the task should:
1. Read the chapter file
2. Extract all dialogue using the prompt in references/dialogue_prompt.md
3. Write JSONL to data/extracted/dialogue_CHAPTERNAME.jsonl
4. Return only the file path and entry count
```

### 3. Quality Assurance (two-layer)

**Layer 1: Mechanical checks (Python)**
```bash
python scripts/04_mechanical_qa.py
```
Catches: invalid JSON, missing fields, character name typos, duplicates.

**Layer 2: Semantic verification (LLM, 30% sample)**
```
Use the @extraction-qa agent to verify dialogue_ch01.jsonl against its source chunk.
```
Checks: character attribution accuracy against source text.

**Layer 3: Dispute resolution (if needed)**
```
Use the @extraction-judge agent to resolve disputed entries from the QA report.
```

### 4. Merge
```bash
python scripts/03_merge_outputs.py
```

## Extraction Types

| Type | Output | Reference |
|------|--------|-----------|
| Dialogue | Who said what, with context | `references/dialogue_prompt.md` |
| Character moments | Actions, thoughts, behaviors | `references/character_prompt.md` |
| Narrative style | Author voice, techniques | `references/narrative_prompt.md` |

## Output Format

All outputs are JSONL (one JSON object per line):

```json
{"character": "Pooh", "dialogue": "...", "context": "...", "emotion": "...", "characteristic": true}
```

## Chunk Size Guidance

Default: 1 chapter per chunk (~3-5k words)

If chapters are too long or context issues occur:
```bash
python scripts/02_split_chapters.py --max-words 2000
```

## Directory Structure

```
data/
├── raw/           # Downloaded books
├── chapters/      # Split chunks (input for extraction)
├── extracted/     # JSONL outputs
└── qa/            # QA reports and dispute logs
```

## Subagent Tips

- Run extractions in batches of 4 (Claude Code's sweet spot)
- Each task is independent — safe to retry failed ones
- Check progress: `ls data/extracted/ | wc -l`
- If context gets heavy, start a fresh conversation

## Extending to Other Books

1. Add URL to `scripts/01_download.py`
2. Adjust character names in `references/dialogue_prompt.md`
3. Run the pipeline

Works with any plain text from Project Gutenberg or similar sources.
