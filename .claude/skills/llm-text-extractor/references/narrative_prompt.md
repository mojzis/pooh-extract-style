# Narrative Style Extraction Prompt

Use this prompt when extracting the author's narrative voice and stylistic techniques.

## Prompt Template

```
Read this text and extract passages that showcase the author's distinctive narrative style.

Look for:
- Direct addresses to the reader ("you will remember...", "as you know...")
- Gentle philosophical asides (wisdom wrapped in simple language)
- Playful language (made-up words, deliberate capitalizations, wordplay)
- Ironic understatement (saying less than is meant)
- Conspiratorial narrator voice (warm, knowing tone)

For each passage, output a JSON object with:
- "passage": The text (1-3 sentences)
- "technique": Which technique from the list above
- "voice": Describe the tone (e.g., "warm and knowing", "gently mocking")
- "why_distinctive": What makes this passage special

Output format: JSONL (one JSON object per line)

Be selective — only extract truly distinctive passages, not ordinary narration.

---
TEXT:
{chunk_text}
---

Extract narrative style examples as JSONL:
```

## Technique Definitions

**direct_address**: Narrator speaks to reader
- "If you happen to have read another book about Christopher Robin..."
- "You will remember that..."

**philosophical_aside**: Simple wisdom embedded in story
- "It is hard to be brave, when you're only a Very Small Animal."
- "When you are a Bear of Very Little Brain, and you Think of Things..."

**playful_language**: Wordplay, invented words, capitalizations
- "a Heffalump", "Thingish", "a Very Important Thing"
- Deliberate misspellings, creative grammar

**understatement**: Saying less than meant, dry humor
- "It was not long before he found one."
- "This did not seem to help."

**conspiratorial_voice**: Warm, amused narrator sharing with reader
- The knowing tone that treats child's play as serious
- Gentle irony about characters' self-importance

## Example Output

```json
{"passage": "It is hard to be brave, when you're only a Very Small Animal.", "technique": "philosophical_aside", "voice": "tender, understanding", "why_distinctive": "Universal truth delivered through children's story lens"}
{"passage": "Here is Edward Bear, coming downstairs now, bump, bump, bump, on the back of his head. It is, as far as he knows, the only way of coming downstairs.", "technique": "understatement", "voice": "affectionate, amused", "why_distinctive": "Treats absurd discomfort as normal, revealing character's accepting nature"}
{"passage": "If you happen to have read another book about Christopher Robin, you may remember that he once had a swan (or the swan had Christopher Robin, I don't know which).", "technique": "direct_address", "voice": "conversational, playfully uncertain", "why_distinctive": "Invites reader into shared memory while being charmingly vague"}
```

## Notes

- Quality over quantity — 3-5 great examples per chapter is plenty
- The "why_distinctive" field is crucial for understanding the style
- Skip ordinary narration — we want the *memorable* turns of phrase
- This is about the author's voice, not character voice
