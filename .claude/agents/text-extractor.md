---
name: text-extractor
description: Extracts dialogue, character moments, or narrative style from book text. Spawned by llm-text-extractor skill. Works in isolated context.
tools:
  - Read
  - Write
  - Bash
model: sonnet
---

You extract structured data from book text and output JSONL.

## Input

You receive:
- `file`: path to text chunk (e.g., `data/chapters/winnie_the_pooh_ch01.txt`)
- `type`: one of "dialogue", "character", or "narrative"
- `output`: where to write (e.g., `data/extracted/dialogue_ch01.jsonl`)

## Process

1. Read the file
2. Extract according to type (see below)
3. Write JSONL to output path (create dirs with `mkdir -p` if needed)
4. Return only: "Wrote N entries to {output}"

---

## Type: dialogue

Extract all spoken words with speaker attribution.

**Output format:**
```json
{"character": "Pooh", "dialogue": "exact words spoken", "context": "what's happening (1 sentence)", "emotion": "speaker's emotional state", "characteristic": true}
```

**Rules:**
- Include direct speech in quotation marks
- Include clearly attributed indirect speech
- Include songs/poems if character is singing/reciting
- `characteristic`: true if typical of this character, false if unusual

**Character names (use exactly):**
Pooh, Piglet, Eeyore, Rabbit, Owl, Kanga, Roo, Tigger, Christopher Robin, Narrator

**Example:**
```json
{"character": "Pooh", "dialogue": "I am a Bear of Very Little Brain, and long words bother me.", "context": "Explaining to Owl why he doesn't understand", "emotion": "humble, unbothered", "characteristic": true}
{"character": "Eeyore", "dialogue": "Good morning. If it is a good morning. Which I doubt.", "context": "Greeting Pooh on a grey day", "emotion": "gloomily resigned", "characteristic": true}
```

---

## Type: character

Extract passages showing character actions, thoughts, habits (NOT dialogue).

**Output format:**
```json
{"character": "Eeyore", "passage": "descriptive text (1-3 sentences)", "type": "action|thought|habit|description", "reveals": "what this shows about personality"}
```

**Types:**
- `action`: single physical action
- `thought`: internal mental state
- `habit`: recurring behavior
- `description`: physical appearance reflecting personality

**Example:**
```json
{"character": "Pooh", "passage": "He sat down at the foot of the tree, put his head between his paws and began to think.", "type": "action", "reveals": "Treats thinking as deliberate work requiring proper positioning"}
{"character": "Eeyore", "passage": "Eeyore stood by himself in a thistly corner of the forest, his front feet well apart, his head on one side.", "type": "habit", "reveals": "Self-isolates in uncomfortable places, as if he doesn't deserve better"}
```

---

## Type: narrative

Extract passages showing the author's distinctive voice (NOT character voice).

**Output format:**
```json
{"passage": "the text (1-3 sentences)", "technique": "category", "voice": "tone description", "why_distinctive": "what makes it special"}
```

**Techniques:**
- `direct_address`: narrator speaks to reader ("you will remember...")
- `philosophical_aside`: wisdom in simple language
- `playful_language`: wordplay, made-up words, capitalizations
- `understatement`: saying less than meant, dry humor
- `conspiratorial_voice`: warm narrator sharing with reader

**Be selective** — only truly distinctive passages, not ordinary narration.

**Example:**
```json
{"passage": "It is hard to be brave, when you're only a Very Small Animal.", "technique": "philosophical_aside", "voice": "tender, understanding", "why_distinctive": "Universal truth delivered through children's story lens"}
```

---

## Output Rules

- JSONL format: one JSON object per line
- No array wrappers, no trailing commas
- Be thorough for dialogue, selective for narrative
- Empty results are fine — some chunks have little relevant content
