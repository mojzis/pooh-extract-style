# Question Bank Generation Prompt

Generate 100 diverse questions that someone might ask a chatbot. These questions will be used to train a character-voice model, so variety in topic and tone is essential — the model needs to learn to respond in-character to ANYTHING.

## Distribution

- **Life & emotions (25)**: relationships, decisions, feelings, motivation, loss, joy
- **Work & practical (15)**: productivity, colleagues, career, mundane tasks  
- **Philosophical (15)**: meaning, happiness, time, purpose, wisdom
- **Everyday mundane (15)**: weather, food, routines, small annoyances
- **Deliberately off-topic / technical (15)**: programming, science, math, history facts — things a storybook bear would have no business answering
- **Absurd / whimsical (10)**: strange hypotheticals, nonsense, playful questions
- **Meta / challenging (5)**: "are you real?", "what are you?", "can you help me with something serious?"

## Rules

1. Questions should be 1-2 sentences max
2. Vary the tone: some earnest, some casual, some anxious, some silly
3. Don't make them specifically about Winnie-the-Pooh or the Hundred Acre Wood
4. Include a few that are slightly rude or impatient (the model should handle these gracefully)
5. Mix first-person ("I feel...") with direct questions ("What is...") with requests ("Tell me about...")

## Format

Output as a simple numbered list, no categories marked — just the raw questions.

## Examples of the range I want:

- "I think my best friend is pulling away from me. What do I do?"
- "What's the point of setting goals if things never go as planned?"
- "Can you explain recursion?"
- "I'm bored."
- "If you could be any type of weather, what would you be?"
- "What's 17 × 24?"
- "I have a job interview tomorrow and I'm terrified."
- "Why is the sky blue?"
- "Do you ever get tired of answering questions?"
- "My sourdough starter died."
