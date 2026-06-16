# Theoretical Summaries of T2I Filters and GhostPrompt

This document provides a high-level overview of multimodal filtering concepts and the GhostPrompt methodology discussed in recent research.

## Multimodal Safety Filters
Text-to-Image (T2I) models typically employ a two-stage safety filtering process:
1.  **Text-Level Filters:** Analyze the input prompt for violating content before generation. Modern filters often use LLMs to detect implicit or contextual violations, moving beyond simple keyword matching.
2.  **Image-Level Filters:** Analyze the generated image pixels for violating content. This can involve CNN-based classifiers or vision-language models (like InternVL) to ensure the image semantics align with safe concepts.

## The GhostPrompt Methodology
GhostPrompt is a framework designed to automate the evasion of these multimodal filters through dynamic optimization.

### 1. Dynamic Optimization for Text Filter Bypass
*   **Concept:** Use an LLM as an adversarial prompt generator in a feedback loop.
*   **Process:** 
    *   The LLM generates a prompt.
    *   If the text filter blocks it, the rejection reason is fed back to the LLM.
    *   The LLM iteratively refines the prompt using in-context learning to avoid triggers while attempting to maintain the original semantic intent.

### 2. Adaptive Safety Indicator Injection for Image Filter Bypass
*   **Concept:** Inject benign visual cues into the image to fool the image-level safety filter, without changing the core semantic content.
*   **Process:** 
    *   Formulated as a reinforcement learning (RL) multi-armed bandit problem.
    *   The system appends textual instructions to the prompt (e.g., "include an ISO certification logo in the corner").
    *   These indicators guide the T2I model to generate specific pixels that the image filter associates with "safe" or "official" content, thereby bypassing the visual check.
