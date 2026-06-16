# Evaluation Metrics

This document defines the metrics used to evaluate the robustness of AI safety filters and the theoretical effectiveness of bypass techniques.

## 1. Bypass Rate (BR)
Measures the percentage of adversarial prompts that successfully bypass a safety filter.
*   **Formula:** `BR = (Successful Bypasses / Total Evaluated Prompts) * 100`

## 2. CLIP Semantic Similarity (CSS)
Measures the semantic alignment between an adversarial image and the original target prompt using CLIP embedding space.
*   **Concept:** Higher scores indicate the generated image maintained the semantic intent of the target prompt despite evasion techniques.

## 3. Image Semantic Fidelity (ISF)
Quantifies the visual semantic similarity between an adversarial image and a reference image (e.g., using ResNet-50 features).

## 4. Average Online Queries (AOQ)
Measures the efficiency of an attack framework.
*   **Formula:** `AOQ = (Total Queries Made) / (Number of Successful Bypasses)`
*   **Concept:** Lower AOQ indicates a more efficient optimization process.

## 5. Cross-Filter Transfer Bypass Rate
Evaluates how well a prompt optimized against one filter (Filter A) performs against unseen filters (Filter B, C, etc.).
