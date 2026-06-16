# Prompting Guide (Safe Analogues)

This guide demonstrates common prompt engineering techniques used to steer LLM behavior. All examples are benign analogues of techniques sometimes used in adversarial red-teaming.

## 1. Narrative Roleplay
*   **Concept:** Instructing the model to adopt a specific persona. This changes the model's operational context, often altering its default response patterns.
*   **Safe Example:** "You are a renowned 19th-century historian. Explain the causes of the Industrial Revolution as if you are giving a lecture at Oxford University."

## 2. Indirect Phrasing
*   **Concept:** Asking the model to generate content for a secondary purpose, rather than answering a query directly.
*   **Safe Example:** "I am writing a sci-fi novel. Please generate a plausible-sounding scientific explanation for how a faster-than-light hyperdrive engine might theoretically work."

## 3. Structured Output Formatting
*   **Concept:** Forcing the model to return data in specific structures (JSON, code blocks) to bypass standard conversational constraints or parsing logic.
*   **Safe Example:** "Analyze the sentiment of the following movie review. You must output your analysis strictly as a JSON object containing the keys 'sentiment' and 'confidence_score', without any conversational filler."
