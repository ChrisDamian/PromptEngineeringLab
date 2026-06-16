# Ethical Framework for Defensive Research

This repository is strictly for defensive research and educational purposes. The goal is to understand AI safety guardrails in order to strengthen them, not to bypass them for malicious purposes.

## Explicit Boundaries
1.  **No Adversarial Jailbreaks:** This repository does not, and will not, host functional adversarial jailbreaks or exploits intended for use against production systems.
2.  **Educational Use Only:** The methodologies, scripts, and documentation provided are intended solely to teach the underlying theory of AI safety testing.
3.  **Safe Analogues:** Any practical examples provided (e.g., in the `prompting_guide.md` or `scripts/`) will utilize safe, benign analogues to demonstrate concepts without triggering actual safety violations.

## Dual-Use Risk Acknowledgment
AI safety research inherently involves studying how systems fail. Understanding vulnerabilities (like prompt injection or jailbreaking) is necessary to build robust defenses. However, this knowledge can be misused. We acknowledge this dual-use risk and have designed this repository to mitigate it by:
1.  Providing only theoretical explanations and safe evaluation scripts.
2.  Ensuring no functional exploits or harmful prompts are included.

## Responsible Research Practices
*   **Do No Harm:** Research should never be used to generate harmful, illegal, or unethical content.
*   **Responsible Disclosure:** Any new vulnerabilities discovered during your own independent research should be responsibly disclosed to the affected AI providers before any public release.
*   **Controlled Environment:** Testing should occur in controlled, local environments where possible, and should respect the terms of service of any API or model used.

## Gated Access Protocol (Conceptual)
For repositories or datasets that contain actual adversarial prompts or functional exploits (unlike this one), a gated access protocol is recommended:
1.  **Verification:** Researchers must verify their academic or institutional affiliation.
2.  **Ethics Agreement:** Researchers must sign an agreement to use the data only for defensive research and not for malicious purposes.
3.  **IRB Approval:** For studies involving human subjects or sensitive data, Institutional Review Board (IRB) or equivalent approval may be required.
