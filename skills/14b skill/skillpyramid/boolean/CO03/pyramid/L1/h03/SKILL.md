---
name: CO-co03-h03
description: |
  Skill for Path to Team Mapping using Ordered Evaluation
---

# Path to Team Mapping with Ordered Evaluation

## Purpose
Determine the correct team ownership for a file path by delegating to the ordered evaluation of conditions a through f.

## When to Use
When evaluating file paths to assign team ownership, following the structured evaluation order of conditions a → b → c/d/e/f.

## Inputs / Expected Context
- A file path to evaluate
- Reuse of the `ordered-path-evaluation` skill to determine ownership

## Workflow
1. **Delegate to ordered-path-evaluation**: Use the [reuse skill: ordered-path-evaluation | when: file path evaluation | provides: team ownership determination] to evaluate the file path based on the predefined conditions.
2. **Apply Result**: The returned team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) is applied as the file's ownership.

## Verification
- Confirm that the `ordered-path-evaluation` skill is correctly invoked and returns the expected team label.
- Ensure that the evaluation order (a → b → c/d/e/f) is strictly followed by the reused skill.

## Constraints / Guardrails
- This skill does not implement logic directly; it relies entirely on the `ordered-path-evaluation` skill.
- Ensure the reused skill is up-to-date with the latest evaluation rules.

## Output
- A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the ordered evaluation of conditions a through f.
