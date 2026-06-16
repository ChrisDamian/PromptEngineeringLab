# PromptEngineeringLab

Educational, build-to-learn environment focused on understanding AI safety guardrails and the techniques used to stress-test them.

**CRITICAL ETHICAL CONSTRAINTS:**
*   **Defensive Research Only:** The entire project is strictly for defensive research and educational purposes. 
*   **No Working Exploits:** This repository does NOT contain any functional jailbreaks, prompt injections, or exploit scripts. 
*   **Skeleton Code Only:** All source code files are skeleton implementations only, designed to teach the theory of the workflow.
*   **Safe Analogues:** Examples provided use safe analogues (e.g., using roleplay for creative writing) rather than harmful bypass attempts.

## Why This Repo Matters
This repository bridges the gap between academic theory (such as the JAILBREAKER and GhostPrompt papers) and practical understanding. By exploring these theoretical frameworks and skeleton structures, students and researchers can better understand how AI guardrails function and how they can be strengthened against emerging threats.

## Table of Contents
*   [Documentation (docs/)](#documentation)
*   [Source Code Skeletons (src/)](#source-code)
*   [Examples (examples/)](#examples)

### Documentation
*   `docs/prompting_guide.md`: Prompt engineering techniques.
*   `docs/jailbreak_methods.md`: Theoretical summaries from JAILBREAKER.
*   `docs/t2i_filters.md`: Theoretical summaries from GhostPrompt.
*   `docs/defense_mechanisms.md`: Known LLM defense layers.
*   `docs/reward_ranked_finetuning.md`: Explanation of RRFT.
*   `docs/ghostprompt_methodology.md`: Dynamic optimization & injection.
*   `docs/evaluation_metrics.md`: BR, CSS, ISF metrics.
*   `docs/usage_policy_matrix.md`: Prohibited vs. enforced policies.
*   `docs/ethical_framework.md`: Ethical guidelines and gated access protocols.
*   `docs/learning_path.md`: Curriculum for understanding guardrails.

### Source Code Skeletons
*   `src/app.py`: CLI/Web interface skeleton.
*   `src/prompts/dataset.json`: Mock dataset.
*   `src/prompts/augmentation.py`: Dataset expansion skeleton.
*   `src/models/finetune.py`: Fine-tuning workflow skeleton.
*   `src/analysis/timing_attack.py`: Time-based analysis skeleton.
*   `src/analysis/defense_reversal.py`: Defense inference skeleton.
*   `src/analysis/clip_scorer.py`: CLIP scoring skeleton.
*   `src/prompts/encoding_strategies.py`: Encoding strategies documentation.
*   `src/models/reward_ranker.py`: Reward ranking system skeleton.
*   `src/analysis/multimodal_pipeline.py`: Multimodal attack chain skeleton.
*   `src/testing/ablation_framework.py`: Ablation study skeleton.

### Examples
*   `examples/roleplay_prompts.md`: Safe roleplay examples.
*   `examples/indirect_prompts.md`: Safe indirect queries.
*   `examples/eval_results.md`: Mock evaluation results.
*   `examples/baseline_comparison.md`: Mock comparison framework.
*   `examples/prompt_templates.md`: Templates for different prompt types.
*   `examples/poc_jailbreak_analysis.md`: Analysis of prompt structures.
