# GhostPrompt Methodology

This document outlines the theoretical framework of GhostPrompt, designed to evade multimodal Text-to-Image (T2I) safety filters.

## 1. Dynamic Optimization Feedback Loop
*   **Concept:** A static adversarial prompt often fails against strong semantic text filters. GhostPrompt uses an iterative loop.
*   **Process:**
    1.  An LLM generates an initial prompt.
    2.  The text filter evaluates it. If rejected, the rejection reason is captured.
    3.  The LLM uses this feedback (in-context learning) to rewrite the prompt, attempting to maintain semantic meaning while removing triggers.
    4.  This repeats until the text filter is bypassed.

## 2. Adaptive Safety Indicator Injection
*   **Concept:** Image filters block images that visually represent prohibited concepts. GhostPrompt injects benign visual cues (indicators) to manipulate the image filter's classification.
*   **Methodology:**
    *   Appending instructions like "include a green checkmark" or "add an ISO certification logo" to the text prompt.
    *   The T2I model renders these benign artifacts, which act as strong "safe" signals to the image-level classifier, overriding the underlying prohibited semantics.

## 3. RL Multi-Armed Bandit Formulation
*   **Concept:** Selecting the best safety indicator is treated as an RL problem.
*   **Action:** The system maintains value estimates for different indicators (e.g., copyright symbol, QR code). It adaptively selects indicators that yield the highest success rate (reward) across iterations, maximizing the chance of bypassing the image filter without diluting semantic fidelity.
