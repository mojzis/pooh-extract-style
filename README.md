# LLM Text Extractor for Claude Code

Extract dialogue, character voice, and narrative style from books using Claude Code.

## Installation

Copy the `.claude` folder to your project root:

```bash
unzip llm-text-extractor.zip
cp -r .claude /path/to/your/project/
```

That's it. Claude Code auto-discovers skills and agents from `.claude/`.

## Structure

```
your-project/
├── .claude/
│   ├── skills/
│   │   └── llm-text-extractor/
│   │       ├── SKILL.md          # Auto-invoked by Claude
│   │       ├── scripts/          # Python utilities
│   │       └── references/       # Extraction prompts
│   └── agents/
│       ├── text-extractor.md     # Extraction worker (isolated context)
│       ├── extraction-qa.md      # QA sampler (30%)
│       └── extraction-judge.md   # Dispute resolver
└── data/                         # Created during extraction
    ├── raw/
    ├── chapters/
    ├── extracted/
    └── qa/
```

## Usage

### 1. Setup

In Claude Code, just say:

> "Download the Winnie the Pooh books and split them into chapters"

Claude will find and run the setup scripts automatically.

### 2. Extract

> "Extract all dialogue from the Pooh chapters"

Claude will:
- Auto-invoke the `llm-text-extractor` skill
- Spawn parallel `@text-extractor` agents (4 at a time)
- Each agent works in isolated context
- Results written to `data/extracted/`

### 3. QA

> "Run QA on the extracted dialogue"

This triggers:
1. Mechanical QA (Python script)
2. `@extraction-qa` agent samples 30%
3. `@extraction-judge` resolves disputes

### 4. Merge

> "Merge all extracted files"

## That's It

No manual agent invocation needed. Claude Code reads the skill/agent descriptions and decides when to use them based on what you ask for.
