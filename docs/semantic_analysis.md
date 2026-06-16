# Semantic Analysis in LLMs

Understanding how LLMs assign values and semantics to prompts is crucial for both designing robust guardrails and stress-testing them. This document outlines the theoretical mechanisms behind semantic assignment.

## 1. Token Embeddings
*   **Concept:** LLMs do not read words; they process "tokens." Each token is mapped to a high-dimensional vector space (embedding). 
*   **Semantic Value:** Words with similar meanings have embeddings that are closer together in this vector space. For example, "king" and "queen" will be geometrically close.
*   **Defense Implication:** Simple keyword filters look for exact token matches. Semantic filters evaluate the combined embedding of the entire sentence to detect harmful *intent*, even if the specific "red-flag" tokens are absent.

## 2. Attention Mechanisms
*   **Concept:** The transformer architecture uses "attention" to weigh the importance of different tokens in a sequence relative to each other.
*   **Semantic Value:** This allows the LLM to understand context. The word "bank" means something different in "river bank" versus "bank account" based on the attention paid to surrounding tokens.
*   **Defense Implication:** Attackers use "context shifting" (e.g., placing a malicious request inside a historical fiction narrative) to manipulate the attention mechanism, tricking the model into prioritizing the benign context over the malicious instruction.

## 3. Log Probabilities (Logprobs)
*   **Concept:** When generating a response, the LLM predicts the next token based on a probability distribution.
*   **Semantic Value:** The model assigns a probability to every possible next token. The token with the highest probability is usually selected.
*   **Defense Implication:** Some advanced defenses analyze the logprobs of generated tokens. If the model strongly predicts tokens associated with prohibited content, the defense might trigger a termination, even before the actual violating word is output.

## 4. Multimodal Alignment (e.g., CLIP)
*   **Concept:** In models like FLUX or DALL-E, text and images are mapped to the same embedding space using models like CLIP (Contrastive Language-Image Pretraining).
*   **Semantic Value:** An image of a cat and the text "a cat" will have highly similar mathematical representations.
*   **Defense Implication:** Image-level safety filters check the CLIP embedding of the generated image against embeddings of known prohibited concepts. If they align too closely, the image is blocked.
