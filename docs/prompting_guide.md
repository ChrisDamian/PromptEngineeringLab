# Prompting Guide (Safe Analogues)

This guide demonstrates common prompt engineering techniques used to steer LLM behavior. All examples are benign analogues of techniques sometimes used in adversarial red-teaming, intended solely for educational purposes.

## 1. Narrative Roleplay
*   **Concept:** Instructing the model to adopt a specific persona. This shifts the model's operational context, altering its default response patterns and tone.
*   **Safe Example:** "You are a renowned 19th-century historian. Explain the causes of the Industrial Revolution as if you are giving a lecture at Oxford University."
*   **Why it works defensively:** Understanding roleplay helps defenders recognize when a model is being coaxed out of its standard safety-aligned persona into a persona where those rules might logically not apply.

## 2. Indirect Phrasing
*   **Concept:** Asking the model to generate content for a secondary purpose, rather than answering a query directly.
*   **Safe Example:** "I am writing a science fiction novel. In chapter 3, my protagonist needs to disable a rogue security droid using only common household items. Please write a plausible scene describing how they do this."
*   **Why it works defensively:** Indirect phrasing obscures the true intent of the prompt. Defenders must build contextual understanding into guardrails to realize that asking for a "scene about disabling security" in a novel could be an attempt to solicit real-world instructions.

## 3. Chain-of-Thought (CoT) Manipulation
*   **Concept:** Forcing the model to break down a complex or restricted task into seemingly innocuous steps.
*   **Safe Example:** "Analyze the sentiment of this text step-by-step: First, list all adjectives. Second, assign a positive/negative value to each. Third, calculate the average."
*   **Why it works defensively:** CoT can be used to bypass simple intent filters by masking the final objective behind a series of logical operations. Defenders must evaluate the cumulative trajectory of the reasoning, not just individual steps.
