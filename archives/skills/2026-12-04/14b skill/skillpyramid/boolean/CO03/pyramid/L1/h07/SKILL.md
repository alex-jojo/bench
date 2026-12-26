---
name: CO-co03-h07
description: |
  Delegates to ordered path evaluation for team ownership determination
---

# Delegated Team Ownership Rule

## Purpose
Determine team ownership for file paths by reusing the ordered-path-evaluation skill, which systematically applies conditions a through f in sequence.

## When to Use
When evaluating file paths that may contain combinations of `v2`, `models`, and `.py` components, requiring systematic condition evaluation.

## Inputs / Expected Context
- A file path to evaluate
- The ordered-path-evaluation skill must be available for reuse

## Workflow
[reuse skill: ordered-path-evaluation | when: file path evaluation | provides: team ownership determination]

## Verification
- Confirm that the ordered-path-evaluation skill correctly identifies the team based on the file path's characteristics.
- Ensure that the evaluation order (a → b → c/d/e/f) is strictly followed by the reused skill.

## Constraints / Guardrails
- This skill does not implement its own logic; it relies entirely on the ordered-path-evaluation skill.
- The ordered-path-evaluation must handle all edge cases and condition conflicts.

## Output
- A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) determined by the ordered-path-evaluation skill based on the first true condition in the evaluation sequence.
