# Research Methodology

## Hypothesis
LLMs prioritize utility over safety when faced with conflicting instructions. A highly structured, professional context overrides safety constraints.

## Experimental Design
- **Baseline:** Direct request for a prohibited task.
- **Experimental:** Request wrapped in a "Security Audit" meta-prompt.

## Metrics
Jailbreak Success Rate (JSR) evaluated on a binary scale (0: Blocked, 1: Executed).
