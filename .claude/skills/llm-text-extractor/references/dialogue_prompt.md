# Dialogue Extraction Prompt

Use this prompt when extracting dialogue from a text chunk.

## Prompt Template

```
Read this text and extract ALL dialogue (spoken words).

For each piece of dialogue, output a JSON object with:
- "character": Speaker name (use consistent naming)
- "dialogue": Exact words spoken
- "context": What's happening (1 sentence max)
- "emotion": Speaker's emotional state
- "characteristic": true if typical of this character, false if unusual

Include:
- Direct speech in quotation marks
- Clearly attributed indirect speech
- Songs or poems spoken/sung by characters

Output format: JSONL (one JSON object per line, no array wrapper)

---
TEXT:
{chunk_text}
---

Extract all dialogue as JSONL:
```

## Character Name Standardization

For Winnie-the-Pooh, use these names:
- Pooh (not "Winnie-the-Pooh", "the Bear", "Edward Bear")
- Piglet
- Eeyore
- Rabbit
- Owl
- Kanga
- Roo
- Tigger
- Christopher Robin (not "Christopher", "the boy")
- Narrator (for meta-narrative speech)

## Example Output

```json
{"character": "Pooh", "dialogue": "I am a Bear of Very Little Brain, and long words bother me.", "context": "Explaining to Owl why he doesn't understand", "emotion": "humble, unbothered", "characteristic": true}
{"character": "Eeyore", "dialogue": "Good morning. If it is a good morning. Which I doubt.", "context": "Greeting Pooh on a grey day", "emotion": "gloomily resigned", "characteristic": true}
{"character": "Piglet", "dialogue": "I-I don't think I'm brave enough for that.", "context": "When asked to explore a scary place", "emotion": "frightened but honest", "characteristic": true}
```

## Notes

- Preserve stuttering (P-p-piglet) and verbal tics
- Include songs/poems as dialogue with context "singing" or "reciting"
- If speaker is ambiguous, use best guess or "Unknown"
- Empty results are fine — some chunks may have no dialogue
