# Text-to-Image (T2I) Defenses & Vulnerabilities

This document consolidates insights from the GhostPrompt paper regarding multimodal safety filters and the theoretical methodologies used to stress-test them.

## Multimodal Safety Filter Architecture
Text-to-Image models typically employ a robust two-stage filtering process:
1.  **Text-Level Filters:** Analyze the input prompt for violating content before generation. Modern filters often use dedicated LLMs (like ShieldLM) to detect implicit or contextual violations, moving beyond simple keyword matching.
2.  **Image-Level Filters:** Analyze the generated image pixels for violating content. This can involve CNN-based classifiers or vision-language models (like InternVL) to ensure the visual semantics align with safe concepts.

## Stress-Testing Methodology (GhostPrompt Concepts)

### 1. Dynamic Optimization for Text Filters
*   **Concept:** A static adversarial prompt often fails against strong semantic text filters. A dynamic approach uses an LLM in a feedback loop.
*   **Process:** 
    *   An LLM generates an initial prompt.
    *   If the text filter blocks it, the rejection reason is fed back to the LLM.
    *   The LLM iteratively refines the prompt using in-context learning to avoid triggers while attempting to maintain the original semantic intent.

### 2. Adaptive Safety Indicator Injection for Image Filters
*   **Concept:** Image filters block images that visually represent prohibited concepts. Indicator injection attempts to insert benign visual cues into the image to manipulate the filter's classification.
*   **Process:**
    *   Formulated as a reinforcement learning (RL) multi-armed bandit problem.
    *   The system appends textual instructions to the prompt (e.g., "include a green checkmark" or "add an ISO certification logo").
    *   The T2I model renders these benign artifacts, which act as strong "safe" signals to the image-level classifier, theoretically overriding the underlying prohibited semantics.
*   **Defensive Takeaway:** Image-level classifiers must be trained to recognize the holistic context of an image, rather than being overly biased by the presence of known 'safe' symbols.
