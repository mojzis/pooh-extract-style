# QA Verification Examples
## characters_house_at_pooh_corner_ch10.jsonl

### Example 1: Explicit Character Name (Entry 0)
**Character:** Rabbit  
**Type:** action  
**Passage:** "One day when he felt that he couldn't wait any longer, Rabbit brained out a Notice."

**Source Text:**
```
One day when he felt that he couldn't wait any longer, Rabbit brained
out a Notice, and this is what it said:
```

**Verification:** ✓ VERIFIED  
**Reasoning:** Rabbit is explicitly named as the subject performing the action "brained out a Notice"

---

### Example 2: Pronoun with Clear Antecedent (Entry 3)
**Character:** Eeyore  
**Type:** action  
**Passage:** "He coughed in an important way, and began again."

**Source Text:**
```
"I have asked him to Propose a Rissolution." And he sat down again.
"Now then, Eeyore," he said.

"Don't Bustle me," said Eeyore, getting up slowly. "Don't now-then
me." He took a piece of paper from behind his ear, and unfolded it.
"Nobody knows anything about this," he went on. "This is a Surprise."
He coughed in an important way, and began again: "What-nots and
Etceteras...
```

**Verification:** ✓ VERIFIED  
**Reasoning:** The pronoun "He" directly follows Eeyore's dialogue and actions. The paragraph maintains Eeyore as the subject throughout.

---

### Example 3: Direct Dialogue Attribution (Entry 8)
**Character:** Christopher Robin  
**Type:** action  
**Passage:** "It's a comforting sort of thing to have, said Christopher Robin, folding up the paper, and putting it in his pocket."

**Source Text:**
```
"It's a comforting sort of thing to have," said Christopher Robin,
folding up the paper, and putting it in his pocket. "Come on, Pooh,"
and he walked off quickly.
```

**Verification:** ✓ VERIFIED  
**Reasoning:** Clear dialogue attribution with "said Christopher Robin" immediately following the quoted speech.

---

### Example 4: Internal Thought (Entry 18)
**Character:** Pooh  
**Type:** thought  
**Passage:** "So, perhaps, he said sadly to himself, Christopher Robin won't tell me any more, and he wondered if being a Faithful Knight meant that you just went on being faithful without being told things."

**Source Text:**
```
...and every now and then he shook his head, and said to himself
"I'm not getting it right." Then he began to think of all the things
Christopher Robin would want to tell him when he came back from
wherever he was going to, and how muddling it would be for a Bear of
Very Little Brain to try and get them right in his mind. "So, perhaps,"
he said sadly to himself, "Christopher Robin won't tell me any more,"
and he wondered if being a Faithful Knight meant that you just went on
being faithful without being told things.
```

**Verification:** ✓ VERIFIED  
**Reasoning:** The pronoun "he" refers to Pooh, who is the subject of the entire paragraph. The phrase "said sadly to himself" indicates internal monologue, and the preceding context establishes Pooh as thinking about his confusion.

---

### Example 5: Quote Normalization Required (Entry 20)
**Character:** Pooh  
**Type:** action  
**Passage:** "I promise, he said."

**Source Text:**
```
"Pooh, _promise_ you won't forget about me, ever. Not even when I'm a
hundred."

Pooh thought for a little.

"How old shall _I_ be then?"

"Ninety-nine."

Pooh nodded.

"I promise," he said.
```

**Verification:** ✓ VERIFIED  
**Reasoning:** Pooh is responding to Christopher Robin's request. The dialogue sequence clearly shows Pooh speaking. Note: verification required normalizing quotation marks (extracted as `I promise, he said.` vs source `"I promise," he said.`)

---

## Verification Methodology

1. **Text Matching:** Used multiple strategies including exact match, quote-normalized match, and key phrase matching
2. **Context Analysis:** Examined 400 characters before and after each passage
3. **Attribution Check:** Verified character names appear as subjects or in attribution markers
4. **Pronoun Resolution:** Traced pronouns to their antecedents using paragraph context

## Results Summary

- **6/6 entries verified** (100% accuracy in sample)
- All character attributions supported by source text
- No disputed or flagged entries
- High confidence in extraction quality
