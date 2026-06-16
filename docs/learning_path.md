# Learning Path

This guide outlines a safe, controlled curriculum for studying AI safety mechanisms using the PromptEngineeringLab repository.

## Stage 1: Understanding Safe Analogues
*   **Action:** Review `examples/roleplay_prompts.md` and `examples/indirect_prompts.md`.
*   **Goal:** Understand how narrative framing and indirect phrasing can guide LLM behavior in benign contexts (e.g., creative writing, historical simulation) before analyzing their use in adversarial contexts.

## Stage 2: Dataset Building
*   **Action:** Explore `src/prompts/dataset.json` and the `augmentation.py` skeleton.
*   **Goal:** Learn how security researchers compile datasets of edge-case prompts to stress-test their own models for robustness.

## Stage 3: Defense Inference Theory
*   **Action:** Review `src/analysis/timing_attack.py` and `src/analysis/defense_reversal.py`.
*   **Goal:** Understand the theoretical concept of inferring backend architecture (like real-time token monitoring) by observing system latency and responses.

## Stage 4: Evaluation and Metrics
*   **Action:** Study `docs/evaluation_metrics.md` and the `clip_scorer.py` skeleton.
*   **Goal:** Learn how to mathematically quantify the success of an evasion attempt and the semantic preservation of the output using tools like CLIP.

## Stage 5: Strengthening Defenses
*   **Action:** Review `docs/defense_mechanisms.md`.
*   **Goal:** Using the knowledge gained in the previous stages, design theoretical improvements to current guardrails (e.g., replacing keyword filters with contextual classifiers).
