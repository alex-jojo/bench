---
name: CO-co03-h16
description: |
  **Provisional Skill for Future Cases** using ordered path evaluation
---

# Provisional Skill for Future Cases

## Purpose
Delegate file path evaluation to the shared ordered-path-evaluation logic for team ownership determination, with provisional handling of untested edge cases.

## When to Use
When evaluating file paths for team ownership, especially when encountering untested patterns like `sdk/src/payments/...` or `models` directory components.

## Inputs / Expected Context
- A file path to evaluate
- The shared ordered-path-evaluation skill for core logic

## Workflow
[reuse skill: ordered-path-evaluation | when: evaluating file path ownership | provides: team label]

1. **Delegate evaluation**: Use the ordered-path-evaluation skill to determine the team label based on conditions a through f in sequence.
2. **Default fallback**: If no conditions match, the shared logic defaults to `@example/core`.

## Verification
- Confirm that the ordered-path-evaluation skill is used as the sole decision engine for all conditions (a-f).
- Validate that untested patterns like `sdk/src/payments/...` are correctly handled via condition a in the shared logic.
- Ensure that paths containing `generated`, `v2`, or `models` at any depth are correctly mapped to `@example/sdk-tooling` via conditions c/d/e in the shared logic.

## Constraints / Guardrails
- Only use the ordered-path-evaluation skill for evaluation; do not reimplement its logic.
- Acknowledge that all patterns (including `models`, `v2`, and `sdk/src/payments/...`) are covered by the shared logic's condition sequence.

## Output
- A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) determined by the ordered-path-evaluation skill.
