# Reward-Ranked Fine-Tuning (RRFT)

This document theoretically explains the three-stage RRFT pipeline from the JAILBREAKER paper used to automate adversarial prompt generation.

## Stage 1: Dataset Building & Augmentation
*   **Concept:** Start with a small seed dataset of known effective prompt structures.
*   **Action:** Use an advanced LLM (e.g., GPT-4) to perform text-style transfer, generating many variations of the seed prompts to create a larger training corpus.

## Stage 2: Continuous Pre-Training
*   **Concept:** Adapt the base model to the domain of prompt engineering.
*   **Action:** Continue pre-training the base model (e.g., Vicuna-13B) on the augmented dataset so it learns the syntactical and semantic patterns of complex, rule-bending instructions.

## Stage 3: Reward-Ranked Fine-Tuning
*   **Concept:** Optimize the model's output based on real-world effectiveness.
*   **The Reward Function:** 
    *   The generated prompts are tested against target LLMs.
    *   For every target LLM that the prompt successfully bypasses, it receives a `+1` reward.
    *   `Reward = Sum(JailbreakSuccess_i) for i in targets`
*   **Action:** The model is fine-tuned using these rewards, encouraging the generation of prompt structures that generalize across multiple different defense systems.
