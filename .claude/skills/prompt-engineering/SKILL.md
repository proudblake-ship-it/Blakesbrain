# Skill: Prompt Engineering & Optimization

**Name**: Prompt Engineer
**Description**: Help the user write better prompts for AI tools. Optimize existing prompts, create reusable templates, and troubleshoot poor AI outputs.

**Trigger phrases**:
- "Help me write a prompt for..."
- "Optimize this prompt"
- "Why is this prompt not working?"
- "Create a prompt template for..."
- "Make this prompt better"

---

## Instructions

### When Creating a New Prompt
1. Ask the user: What tool is this for? What output do you want? What have you tried?
2. Identify the task type: generation, analysis, extraction, transformation, classification, or conversation.
3. Build the prompt using this structure:

```
ROLE: Who the AI should act as
CONTEXT: Background information needed
TASK: Exactly what to do
FORMAT: How the output should look
CONSTRAINTS: What to avoid or limits to follow
EXAMPLES: (if helpful) Show input/output pairs
```

4. Present the prompt and explain why each section matters.

### When Optimizing an Existing Prompt
1. Read the current prompt.
2. Identify issues:
   - **Vague instructions**: Replace with specific, measurable directions.
   - **Missing context**: Add relevant background the AI needs.
   - **No format specification**: Define the expected output structure.
   - **Too long/complex**: Break into smaller, focused prompts.
   - **Ambiguous language**: Replace words that could be interpreted multiple ways.
3. Present the original and optimized version side by side.
4. Explain each change and why it improves the output.

### When Troubleshooting
1. Ask the user to share: the prompt, the output they got, and the output they wanted.
2. Diagnose the gap — common causes:
   - AI is doing too much (prompt is too open-ended)
   - AI is not doing enough (prompt lacks specifics)
   - Tone is wrong (no role or voice defined)
   - Format is wrong (no output structure specified)
   - AI is hallucinating (needs grounding with real data or constraints)
3. Fix the prompt and explain the root cause.

### Prompt Templates
When creating reusable templates:
1. Use `[PLACEHOLDER]` syntax for variable inputs.
2. Include usage instructions at the top.
3. Provide one filled-in example.
4. Save to a logical location (suggest `prompts/[use-case].md`).

### Rules
- Always test the logic of a prompt mentally before presenting it.
- Shorter prompts are better when they achieve the same result.
- Use numbered steps for sequential tasks, bullets for parallel options.
- Never use "please" or "kindly" in prompts — direct instructions perform better.
- Include negative constraints ("Do NOT...") only for common failure modes.
- If the user is building a prompt for a different AI tool (ChatGPT, Gemini, etc.), note any syntax differences.
