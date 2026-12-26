---
name: CO-co05-h07
description: |
  Skill for Future Cases using hierarchical path evaluation
---

# Skill for Future Cases

## Purpose
Delegate file path evaluation to the hierarchical-path-evaluation skill for determining team ownership based on directory structure and file attributes.

## When to Use
When evaluating file paths that may involve generated model files (e.g., `v2/models/*.py`) but require the prioritized evaluation framework to resolve conflicts with payments directories or test paths.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Access to the hierarchical-path-evaluation skill for core logic

## Workflow
1. [reuse skill: hierarchical-path-evaluation | when: file path evaluation | provides: team ownership determination]
2. Use the output of the hierarchical-path-evaluation skill to assign the appropriate team label.

## Verification
- Confirm that the hierarchical-path-evaluation skill is called first for any path evaluation.
- Validate that the final team assignment respects the prioritized rules (payments > generated/v2/models > tests > default).

## Constraints / Guardrails
- Do not override the prioritized evaluation order defined in the hierarchical-path-evaluation skill.
- Ensure all path evaluations flow through the shared evaluation framework.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical-path-evaluation skill's prioritized rules.
