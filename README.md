# Pooh Style Extractor

Extract training data from Winnie-the-Pooh books using Claude Code.

## Setup

```bash
unzip pooh-extractor.zip
cd pooh-extractor
claude  # Start Claude Code
```

## Usage

Just talk to Claude:

```
> Download the books and extract all dialogue
```

Claude handles the rest — spawning parallel agents, running QA, merging results.

## Output

```
data/extracted/
├── all_dialogue.jsonl     # {"character": "Pooh", "dialogue": "...", ...}
├── all_characters.jsonl   # {"character": "Eeyore", "passage": "...", ...}
└── all_narrative.jsonl    # {"passage": "...", "technique": "...", ...}
```

## Structure

```
.claude/
├── agents/
│   ├── text-extractor.md     # Does extraction (self-contained prompts)
│   ├── extraction-qa.md      # Verifies 30% sample
│   └── extraction-judge.md   # Resolves disputes
└── skills/
    └── llm-text-extractor/
        ├── SKILL.md          # Orchestrates the workflow
        └── scripts/          # Python utilities
```

## License

Public domain source text (A.A. Milne, 1926-1928). Code is yours to use.
