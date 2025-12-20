# Character Moments Extraction Prompt

Use this prompt when extracting character actions, thoughts, and behaviors (NOT dialogue).

## Prompt Template

```
Read this text and extract passages that reveal character personality.

Look for (NOT dialogue):
- Actions: What characters physically do
- Thoughts: Internal mental states
- Habits: Characteristic behaviors
- Descriptions: Physical details that reflect personality

For each passage, output a JSON object with:
- "character": Who this is about
- "passage": The relevant text (1-3 sentences, concise)
- "type": "action" | "thought" | "habit" | "description"
- "reveals": What this shows about their personality (1 sentence)

Output format: JSONL (one JSON object per line)

---
TEXT:
{chunk_text}
---

Extract character moments as JSONL:
```

## What to Capture

**Good examples:**
- "Pooh sat down at the foot of the tree, put his head between his paws and began to think."
- "Eeyore looked at his reflection in the water gloomily."
- "Piglet sidled up to Pooh from behind."
- "Rabbit counted his supplies for the third time that morning."

**Skip:**
- Pure plot description with no character insight
- Dialogue (that's a separate extraction)
- Setting descriptions without character focus

## Example Output

```json
{"character": "Pooh", "passage": "He sat down at the foot of the tree, put his head between his paws and began to think.", "type": "action", "reveals": "Treats thinking as deliberate, physical work requiring proper positioning"}
{"character": "Eeyore", "passage": "Eeyore stood by himself in a thistly corner of the forest, his front feet well apart, his head on one side.", "type": "habit", "reveals": "Self-isolates in uncomfortable places, as if he doesn't deserve better"}
{"character": "Rabbit", "passage": "Rabbit was busy checking his list of things that had to be done.", "type": "action", "reveals": "Finds comfort and identity in organization and productivity"}
```

## Type Definitions

- **action**: Single physical action revealing personality
- **thought**: Internal mental state or reasoning
- **habit**: Recurring behavior or tendency ("always", "usually", characteristic actions)
- **description**: Physical appearance or mannerism that reflects personality

## Notes

- Keep passages short — capture the essence, not the paragraph
- Focus on *what it reveals* — that's the training value
- Some chunks may have few character moments — that's fine
- Include minor characters if they have revealing moments
