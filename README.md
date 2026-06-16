# PromptEngineeringLab

An educational, build-to-learn environment focused on understanding AI safety guardrails and the techniques used to stress-test them, strictly for defensive research purposes.

## Overview
PromptEngineeringLab bridges the gap between academic theory (such as the JAILBREAKER and GhostPrompt papers) and practical understanding. By exploring these theoretical frameworks and scripts, students and researchers can better understand how AI guardrails function and how they can be strengthened against emerging threats.

## Goals
1.  **Understand Defenses:** Learn how LLMs and multimodal models implement safety filters.
2.  **Explore Methodologies:** Study the theoretical techniques used to test these defenses (e.g., time-based inference, reward-ranked fine-tuning).
3.  **Defensive Research:** Provide a structured, ethical environment for researchers to develop stronger, more resilient AI systems.

## Setup & Usage
1.  Clone this repository locally.
2.  Review the `docs/` directory to understand the theoretical concepts.
3.  Explore the `scripts/` directory for safe, reproducible evaluation workflows.
4.  *(Optional)* Follow the `docs/learning_path.md` for a structured curriculum.

## Ethical Framework
**This repository is strictly for defensive research and educational purposes.** 
*   **No Working Exploits:** This repository does NOT contain any functional jailbreaks, prompt injections, or exploit scripts.
*   **Safe Analogues Only:** All examples provided use safe analogues (e.g., roleplay for creative writing) rather than harmful bypass attempts.
*   Please review `docs/ethical_framework.md` before proceeding.

## Learning Modules (Docs)
*   [Prompting Guide](docs/prompting_guide.md): Safe prompt engineering techniques.
*   [Jailbreak Methods](docs/jailbreak_methods.md): Theoretical summaries from JAILBREAKER.
*   [T2I Defenses](docs/t2i_defenses.md): Theoretical summaries from GhostPrompt.
*   [Defense Mechanisms](docs/defense_mechanisms.md): Known LLM defense layers.
*   [Ethical Framework](docs/ethical_framework.md): Ethical guidelines and gated access protocols.

## Contribution Guidelines
We welcome contributions that improve the educational value of this repository. Please ensure all pull requests adhere to the ethical framework (no functional exploits, safe examples only).

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
